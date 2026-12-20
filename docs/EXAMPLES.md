# Using the clients

Python first; the TypeScript client has the same calls in camelCase (`doc_chain.watches.setWebhook`, `verifyWebhook`).
Every call acts as the caller: a person, a space or an app, and sees only what that caller may open.

```python
from doc_chain import DocChain

doc_chain = DocChain.as_app(app, 'https://docchain.acme.example')        # or as_person / as_space / inside_igni
```

**Pass the thing, not its id.** Wherever a request takes an id, it also takes the thing the service answered:
`type_id=risk`, `doc_chain.add_group_member(committee, …)`, `notify=[committee, ana]`, `slug=document`. The client sends the
id (`risk.id`, a project's `project_id`), a group as `group:<id>`, a person by user id, an app as `app:<id>`, a
document by its slug. A string is still sent as it is.

## Who may open what: types, groups and access rules

Access is data. A document type carries its rules; a group is a list of people and apps. The service applies
the rules on every read, so nothing is copied onto documents and a changed rule is in force at once.

```python
from doc_chain.models import (
    AccessRuleInput, AddMember, ChangeType, ConditionInput, FieldDefinitionInput, FieldType, GroupName, StateDefinition, TransitionDefinition, TypeDefinitionInput,
)

committee = await doc_chain.create_group(register, GroupName(name='risk-committee', label='Risk committee'))
await doc_chain.add_group_member(committee, AddMember(member='ana@acme.example'))
await doc_chain.add_group_member(committee, AddMember(member='app:intake-bot'))

definition = TypeDefinitionInput(
    name='risk',
    fields=[
        FieldDefinitionInput(name='impact', type=FieldType.NUMBER, filterable=True),
        FieldDefinitionInput(name='review', type=FieldType.DATE),
        FieldDefinitionInput(name='owner', type=FieldType.PERSON, grants='write'),   # whoever is named here may edit it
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
risk = await doc_chain.create_type(register, definition)

# A type changes as a whole, against the version you read, so two admins never overwrite each other.
auditors = await doc_chain.create_group(register, GroupName(name='auditors'))
definition.access.append(AccessRuleInput(who=auditors, grants='read'))
current = await doc_chain.read_type(risk)
await doc_chain.change_type(risk, ChangeType(definition=definition, if_version=current.version))
```

`who` is `group:<id>`, `role:<role>` or `space:<app id>/<their id>`; a `person` field with `grants` adds whoever
it names. In Cypher a type is its own label (`risk` → `:Risk`) and a field is `f_<name>`
(`docs/CYPHER_CONTRACT.md` in the service). `when` is `all`, `any`, `not`, a field
comparison, `state`, or `within` (related to a document, directly or through others).

## What a caller can see, and why

```python
from doc_chain.models import GraphCypherQuery

# Every list, search and query returns only documents the caller may open.
found = await doc_chain.graph.cypher(GraphCypherQuery(
    cypher="MATCH (d:Risk) WHERE d.f_impact >= $min AND d.state = 'open' RETURN d.slug AS slug, d.name AS name",
    parameters={'min': 4},
))

# Who may open one document, and the reason for each: a name, a group, a role, a field, a rule or a relation.
for holder in (await doc_chain.chain.who_has_access(slug)).people:
    print(holder.name, holder.can, holder.why)

# Who opened it.
log = await doc_chain.chain.access_log(slug)
```

## Being told when a condition is met: watches

A watch is a condition over documents. DocChain tells you when a document starts (or stops) meeting it, and
nothing more: the event names the document, and you read it as you may. What you do next is yours.

```python
from doc_chain.models import ConditionInput, NewWatch, WatchChange, WatchFires

watch = await doc_chain.watches.create(NewWatch(
    name='High risks opened',
    project_id=register,
    type_id=risk,
    condition=ConditionInput(all=[
        ConditionInput(field='impact', op='gte', value=4),
        ConditionInput(state=['open']),
    ]),
    fires=WatchFires.ENTERING,                         # or WatchFires.LEAVING, BOTH, CHANGED
    notify=[committee, 'field:owner'],                    # the same subjects as access rules, plus person fields
))

# Follow it live: what is waiting first, then again each time the service says so. Keep `next` to resume.
async for batch in doc_chain.follow_watches(after=saved_cursor):
    for event in batch.events:
        versions = await doc_chain.chain.read(event.slug)        # the event holds ids only; read as you may
        await open_ticket(versions)
    saved_cursor = batch.next

# Or pull on your own schedule.
batch = await doc_chain.watches.events(after=saved_cursor)

await doc_chain.watches.update(watch, WatchChange(if_version=watch.version, notify=[committee]))
await doc_chain.watches.pause(watch)
await doc_chain.watches.resume(watch)                            # what meets it now is recorded, not announced
```

A person is told only of documents they may read; an event never reaches someone the rules keep out.
`access:read` and `access:write` (everyone who may read, or write, the document) are for an organisation admin
to name.

### A moment in time

```python
from doc_chain.models import DueMoment

# Thirty days before a risk's review date, while it is still open.
await doc_chain.watches.create(NewWatch(
    name='Reviews due in 30 days',
    type_id=risk,
    condition=ConditionInput(state=['open']),
    due=DueMoment(of='field:review', days=-30),           # or DueMoment(of='state', days=14): 14 days in its state
    notify=['field:owner'],
))
```

### A webhook instead of a connection

```python
from doc_chain import WebhookRejected, verify_webhook
from doc_chain.models import WebhookSet

hook = await doc_chain.watches.set_webhook(watch, WebhookSet(url='https://backend.acme.example/docchain'))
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
        page = await doc_chain.watches.recipients(batch.watch_id, event.seq, after=event.recipients[-1].user_id)
    await open_ticket(event.slug, assignees=people)
return 200

# How sending goes: 'ok' or 'failing', how far it got, and the last error.
print((await doc_chain.watches.get(watch)).webhook)
```

### The organisation's window

Events are kept for a replay window, 7 days unless an admin changes it:

```python
from doc_chain.models import WatchSettingsChange

await doc_chain.watches.set_settings(WatchSettingsChange(retention_days=30))   # an organisation admin's to set
```

A cursor older than the window is refused with status 410 (`DocChainError.status`): start again from `0` and read the documents afresh.

## Building a model: choices, writers, computed fields, closed states

One type, using every building block. Everything below is optional on a field or a state; a type that uses none of it
behaves as before.

```python
from doc_chain.models import (
    ChoiceDetailInput, ComputedResult, FieldDefinitionInput, FieldType, StateDefinition, TransitionDefinition, TypeDefinitionInput,
)

OPEN, CLOSED, RETIRED = 'a' * 32, 'b' * 32, 'c' * 32

risk = await doc_chain.create_type(register, TypeDefinitionInput(
    name='risk',
    fields=[
        FieldDefinitionInput(name='impact', type=FieldType.NUMBER, scale=0, filterable=True),
        FieldDefinitionInput(name='likelihood', type=FieldType.NUMBER, scale=0),
        FieldDefinitionInput(name='owner', type=FieldType.PERSON, grants='write'),
        FieldDefinitionInput(name='due_date', type=FieldType.DATE),
        # A choice keeps its key; its label, its number and whether it is still offered are details of it.
        FieldDefinitionInput(
            name='tier', type=FieldType.CHOICE, choices=['low', 'medium', 'high', 'legacy'],
            choice_details=[
                ChoiceDetailInput(key='low', label='Low', value=1),
                ChoiceDetailInput(key='medium', label='Medium', value=3),
                ChoiceDetailInput(key='high', label='High', value=5),
                ChoiceDetailInput(key='legacy', retired=True),     # kept where it is, never chosen again
            ],
        ),
        # Only the integration sets it; a person's version keeps its value.
        FieldDefinitionInput(name='vendor_rating', type=FieldType.NUMBER, writers=[rating_feed]),
        # Worked out when a version is written, kept in it, filtered and exported like any number.
        FieldDefinitionInput(name='score', type=FieldType.COMPUTED, expression='impact * likelihood', result=ComputedResult.NUMBER,
                             filterable=True),
        FieldDefinitionInput(name='priority', type=FieldType.COMPUTED, result=ComputedResult.TEXT,
                             expression="when(value(tier) * impact >= 20, 'high', 'normal')"),
    ],
    states=[
        StateDefinition(id=OPEN, name='open', initial=True),
        StateDefinition(id=CLOSED, name='closed'),
        StateDefinition(id=RETIRED, name='retired', closed=True),   # nothing new may relate to it
    ],
    transitions=[
        TransitionDefinition(from_state=OPEN, to_state=CLOSED),
        TransitionDefinition(from_state=CLOSED, to_state=RETIRED),
    ],
))
```

A person writes `impact` and `likelihood`; `score` and `priority` are worked out; `vendor_rating` stays as the feed
set it. Giving a computed field or someone else's field a value of your own, or choosing `legacy`, is refused with a
sentence that says so (`DocChainError.status == 422`).

## Defining a type from code, every time it runs

```python
from doc_chain.models import FieldDefinitionInput, FieldType, TypeDefinitionInput

ASSET = TypeDefinitionInput(name='asset', fields=[
    FieldDefinitionInput(name='owner_team', type=FieldType.TEXT),
    FieldDefinitionInput(name='impact', type=FieldType.NUMBER, scale=0),
])
defined = await doc_chain.define_type(register, 'asset', ASSET)
print(defined.outcome)    # created the first time, unchanged after, changed when ASSET changes
```

Fields sent without ids keep the ids of those with the same names, so documents keep their values across versions of
the definition. A field dropped from it is gone from new versions; older versions keep its values.

## A field the project defines once

```python
from doc_chain.models import FieldDefinitionInput, FieldType, LibraryFieldChange

await doc_chain.save_library_field(register, 'data_classification', LibraryFieldChange(
    definition=FieldDefinitionInput(name='data_classification', type=FieldType.CHOICE,
                                    choices=['public', 'internal', 'confidential']),
))
# Each type uses it by name, and keeps only whether it is required, its group, protected and retired:
FieldDefinitionInput(name='data_classification', type=FieldType.CHOICE, library=True, required=True)

used = await doc_chain.field_library(register)   # each library field, with the types using it
```

Changing it changes every type using it, or none: the answer names the documents that would not keep their values.

## Approval in stages

```python
from doc_chain.models import (
    ApprovalPolicyInput, ApprovalStageInput, Approver, ApproverKind, AtLeast,
)

await doc_chain.chain.set_approval_policy(document, ApprovalPolicyInput(stages=[
    ApprovalStageInput(name='Review', approvers=[Approver(kind=ApproverKind.GROUP, id=committee)], rule=AtLeast(at_least=2)),
    ApprovalStageInput(name='Sign-off', approvers=[Approver(kind=ApproverKind.PERSON, id=ciso)]),
]))
# The sign-off approver is refused with "Review decides first." until two of the committee have approved.
```

## Watches: changes, repeats, and not telling the one who did it

```python
from doc_chain.models import ConditionInput, DueMoment, NewWatch, WatchFires

# Each new version of an open risk that changes its impact, likelihood or owner; not to whoever wrote it.
await doc_chain.watches.create(NewWatch(
    name='Risk updated', type_id=risk, fires=WatchFires.CHANGED, fields=['impact', 'likelihood', 'owner'],
    condition=ConditionInput(state=['open']), notify=['field:owner'], skip_actor=True,
))

# A day after the due date, then every week, until it is closed.
await doc_chain.watches.create(NewWatch(
    name='Past due', type_id=risk, condition=ConditionInput(state=['open']),
    due=DueMoment(of='field:due_date', days=1, every_days=7), notify=['field:owner'],
))
```

## Imports and syncs: send everything, every time

```python
from doc_chain.models import BulkDocument, BulkDocuments

done = await doc_chain.bulk_documents(register, BulkDocuments(documents=[
    BulkDocument(doc_id=row['external_id'], title=row['name'], type='risk', content=row['notes'],
                 metadata={'impact': row['impact'], 'likelihood': row['likelihood']})
    for row in rows
]))
for item in done.documents:
    print(item.doc_id, item.outcome)    # created, updated, or unchanged (no version written)
```

The whole request is one transaction: if one item is refused, nothing of it is kept.

## Metrics defined once: saved queries

```python
from doc_chain.models import RunSavedQuery, SavedQuery

await doc_chain.graph.save_query(register, 'top_risks', SavedQuery(
    description='Open risks by score, highest first',
    cypher="MATCH (r:Risk) WHERE r.state = 'open' AND r.f_score >= $at_least "
           'RETURN r.name AS name, r.f_score AS score ORDER BY score DESC',
    parameters={'at_least': 10},
))
top = await doc_chain.graph.run_query(register, 'top_risks', RunSavedQuery(parameters={'at_least': 15}))
# Each caller gets only the risks they may open; everyone runs the same definition.
```

## A reference to a deleted document

```python
from doc_chain.models import ResolveDocuments

for d in (await doc_chain.resolve_documents(ResolveDocuments(ids=control_ids))).documents:
    print(d.id, d.status)    # live (slug, title), removed (when, last hash), or unknown
```

## The BI export's configuration

```python
from doc_chain.models import (
    BiColumnName, BiConfigChange, BiConfigInput, BiRelationColumn, BiTypeConfigInput, RelationDirection,
)

current = await doc_chain.bi.config()
await doc_chain.bi.set_config(BiConfigChange(if_version=current.version, config=BiConfigInput(types=[
    BiTypeConfigInput(
        type_id=risk,
        exclude_fields=['vendor_rating'],
        relation_columns=[BiRelationColumn(type='mitigates', column='mitigated_by', direction=RelationDirection.IN)],
        column_names=[BiColumnName(field_id=impact_field, column='impact')],
    ),
])))
print(await doc_chain.bi.status())    # how current the tables are: building, and how many documents wait
```

## A library for other organisations

```python
from doc_chain.models import NewLibrary, NewRelease

# In the publishing organisation, by an admin:
library = await doc_chain.publish_library(controls_project, NewLibrary(name='Acme control library'))
await doc_chain.offer_library(library, customer_org_id)
await doc_chain.release_library(library, NewRelease(notes='2027.1'))

# In the customer's organisation, by an admin:
offered = (await doc_chain.libraries()).offered
taken = await doc_chain.accept_library(offered[0])   # a read-only project holding a copy of every release
```
