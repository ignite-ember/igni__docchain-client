# Using the clients

Python first; the TypeScript client has the same calls in camelCase (`dc.watches.setWebhook`, `verifyWebhook`).
Every call acts as the caller: a person, a space or an app, and sees only what that caller may open.

```python
from igni_artifacts_client import DocChain

dc = DocChain.as_app(app, 'https://docchain.acme.example')        # or as_person / as_space / inside_igni
```

**Pass the thing, not its id.** Wherever a request takes an id, it also takes the thing the service answered:
`type_id=risk`, `dc.add_group_member(committee, …)`, `notify=[committee, ana]`, `slug=document`. The client sends the
id (`risk.id`, a project's `project_id`), a group as `group:<id>`, a person by user id, an app as `app:<id>`, a
document by its slug. A string is still sent as it is.

## Who may open what: types, groups and access rules

Access is data. A document type carries its rules; a group is a list of people and apps. The service applies
the rules on every read, so nothing is copied onto documents and a changed rule is in force at once.

```python
from igni_artifacts_client.models import (
    AccessRuleInput, AddMember, ChangeType, ConditionInput, FieldDefinitionInput, GroupName, StateDefinition,
    TransitionDefinition, TypeDefinitionInput,
)

committee = await dc.create_group(register, GroupName(name='risk-committee', label='Risk committee'))
await dc.add_group_member(committee, AddMember(member='ana@acme.example'))
await dc.add_group_member(committee, AddMember(member='app:intake-bot'))

definition = TypeDefinitionInput(
    name='risk',
    fields=[
        FieldDefinitionInput(name='impact', type='number', filterable=True),
        FieldDefinitionInput(name='review', type='date'),
        FieldDefinitionInput(name='owner', type='person', grants='write'),   # whoever is named here may edit it
    ],
    states=[StateDefinition(name='open', initial=True), StateDefinition(name='closed', final=True)],
    transitions=[TransitionDefinition(from_state='open', to_state='closed', by=[committee])],
    access=[
        AccessRuleInput(who='role:admin', grants='write'),
        # The committee reads every risk once it is high, open or closed.
        AccessRuleInput(
            who=committee, grants='read',
            when=ConditionInput(field='impact', op='gte', value=4),
        ),
    ],
)
risk = await dc.create_type(register, definition)

# A type changes as a whole, against the version you read, so two admins never overwrite each other.
auditors = await dc.create_group(register, GroupName(name='auditors'))
definition.access.append(AccessRuleInput(who=auditors, grants='read'))
current = await dc.read_type(risk)
await dc.change_type(risk, ChangeType(definition=definition, if_version=current.version))
```

`who` is `group:<id>`, `role:<role>` or `space:<app id>/<their id>`; a `person` field with `grants` adds whoever
it names. In Cypher a type is its own label (`risk` → `:Risk`) and a field is `f_<name>`
(`docs/CYPHER_CONTRACT.md` in the service). `when` is `all`, `any`, `not`, a field
comparison, `state`, or `within` (related to a document, directly or through others).

## What a caller can see, and why

```python
from igni_artifacts_client.models import GraphCypherQuery

# Every list, search and query returns only documents the caller may open.
found = await dc.graph.cypher(GraphCypherQuery(
    cypher="MATCH (d:Risk) WHERE d.f_impact >= $min AND d.state = 'open' RETURN d.slug AS slug, d.name AS name",
    parameters={'min': 4},
))

# Who may open one document, and the reason for each: a name, a group, a role, a field, a rule or a relation.
for holder in (await dc.chain.who_has_access(slug)).people:
    print(holder.name, holder.can, holder.why)

# Who opened it.
log = await dc.chain.access_log(slug)
```

## Being told when a condition is met: watches

A watch is a condition over documents. DocChain tells you when a document starts (or stops) meeting it, and
nothing more: the event names the document, and you read it as you may. What you do next is yours.

```python
from igni_artifacts_client.models import ConditionInput, NewWatch, WatchChange

watch = await dc.watches.create(NewWatch(
    name='High risks opened',
    project_id=register,
    type_id=risk,
    condition=ConditionInput(all=[
        ConditionInput(field='impact', op='gte', value=4),
        ConditionInput(state=['open']),
    ]),
    fires='entering',                                     # or 'leaving', 'both'
    notify=[committee, 'field:owner'],                    # the same subjects as access rules, plus person fields
))

# Follow it live: what is waiting first, then again each time the service says so. Keep `next` to resume.
async for batch in dc.follow_watches(after=saved_cursor):
    for event in batch.events:
        versions = await dc.chain.read(event.slug)        # the event holds ids only; read as you may
        await open_ticket(versions)
    saved_cursor = batch.next

# Or pull on your own schedule.
batch = await dc.watches.events(after=saved_cursor)

await dc.watches.update(watch, WatchChange(if_version=watch.version, notify=[committee]))
await dc.watches.pause(watch)
await dc.watches.resume(watch)                            # what meets it now is recorded, not announced
```

A person is told only of documents they may read; an event never reaches someone the rules keep out.
`access:read` and `access:write` (everyone who may read, or write, the document) are for an organisation admin
to name.

### A moment in time

```python
from igni_artifacts_client.models import DueMoment

# Thirty days before a risk's review date, while it is still open.
await dc.watches.create(NewWatch(
    name='Reviews due in 30 days',
    type_id=risk,
    condition=ConditionInput(state=['open']),
    due=DueMoment(of='field:review', days=-30),           # or DueMoment(of='state', days=14): 14 days in its state
    notify=['field:owner'],
))
```

### A webhook instead of a connection

```python
from igni_artifacts_client import WebhookRejected, verify_webhook
from igni_artifacts_client.models import WebhookSet

hook = await dc.watches.set_webhook(watch, WebhookSet(url='https://backend.acme.example/docchain'))
store_secret(hook.secret)                                 # shown this once; setting the webhook again makes a new one

# In your endpoint, with the raw body and the X-DocChain-Signature header:
try:
    batch = verify_webhook(raw_body, headers['X-DocChain-Signature'], load_secret())
except WebhookRejected:
    return 401
if already_taken(headers['Idempotency-Key']):            # a retried batch carries the same key
    return 200
for event in batch.events:
    people = [r.email for r in event.recipients]          # resolved when sent, each checked against access
    if event.recipients_more:
        page = await dc.watches.recipients(batch.watch_id, event.seq, after=event.recipients[-1].user_id)
    await open_ticket(event.slug, assignees=people)
return 200

# How sending goes: 'ok' or 'failing', how far it got, and the last error.
print((await dc.watches.get(watch)).webhook)
```

### The organisation's window

Events are kept for a replay window, 7 days unless an admin changes it:

```python
from igni_artifacts_client.models import WatchSettingsChange

await dc.watches.set_settings(WatchSettingsChange(retention_days=30))   # an organisation admin's to set
```

A cursor older than the window is refused with status 410 (`DocChainError.status`): start again from `0` and read the documents afresh.
