"""A request takes the thing where it takes its id: a group, a type, a project, a person, an app, a document.

What goes on the wire is the id, the slug or the subject, exactly as if the string had been passed. Answers keep their
strings. Driven against a stand-in for the service (`httpx.MockTransport`), so the wire is what is checked.
"""

from __future__ import annotations

import json

import httpx
import pytest
from pydantic import ValidationError

from igni_artifacts_client import DocChain
from igni_artifacts_client.models import (
    AccessRuleInput,
    AddMember,
    ApprovalStageInput,
    Approver,
    BiColumnName,
    BiConfigChange,
    BiConfigInput,
    BiRelationColumn,
    BiTypeConfigInput,
    BulkDelete,
    BulkDocumentAccess,
    ChoiceDetailInput,
    Colleague,
    ComputedResult,
    ConditionInput,
    DecisionState,
    DocumentType,
    FieldDefinitionInput,
    FieldDefinitionOutput,
    FieldType,
    Group,
    GroupName,
    NewWatch,
    OrganisationApp,
    ProjectRow,
    RelationDeclaration,
    ResolveDocuments,
    RunSavedQuery,
    SavedQuery,
    SharedDocumentPublished,
    TransitionDefinition,
    VersionDecision,
    WatchEventView,
    WatchView,
)
from igni_artifacts_client.refs import id_of, slug_of, subject_of

URL = 'https://docchain.test'
COMMITTEE = Group(id='g-1', project_id='p-1', name='committee')
RISK = DocumentType.model_construct(id='t-1', project_id='p-1')
REGISTER = ProjectRow.model_construct(project_id='p-1', name='Register')
ANA = Colleague(user_id='u-ana', email='ana@acme.test', name='Ana')
BOT = OrganisationApp(identity='app:intake', app_id='intake', name='Intake bot')
DOC = SharedDocumentPublished(url='https://docchain.test/d/s-1', slug='s-1', version=1)
WATCH = {
    'id': 'w-1',
    'name': 'High and open',
    'project_id': 'p-1',
    'type_id': 't-1',
    'document_ids': [],
    'condition': None,
    'fires': 'entering',
    'notify': ['group:g-1'],
    'state': 'active',
    'version': 1,
    'created_at': '2026-12-20T09:00:00Z',
}


class Service:
    def __init__(self, answer: dict | None = None) -> None:
        self.answer = answer or {}
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        return httpx.Response(200, json=self.answer)

    def client(self) -> DocChain:
        return DocChain.with_token(URL, lambda: 'token-1', http=httpx.AsyncClient(transport=httpx.MockTransport(self)))


class TestInABody:
    async def test_a_watch_names_its_type_project_and_whom_it_tells_by_the_things(self):
        service = Service(WATCH)

        await service.client().watches.create(
            NewWatch(
                name='High and open',
                project_id=REGISTER,
                type_id=RISK,
                condition=ConditionInput(state=['open']),
                notify=[COMMITTEE, ANA, BOT, 'field:owner'],
            )
        )

        sent = json.loads(service.seen[0].content)
        assert (sent['project_id'], sent['type_id']) == ('p-1', 't-1')
        assert sent['notify'] == ['group:g-1', 'u-ana', 'app:intake', 'field:owner']

    def test_a_rule_a_member_a_transition_and_an_approver_take_them_too(self):
        assert AccessRuleInput(who=COMMITTEE, grants='read').who == 'group:g-1'
        assert AddMember(member=BOT).member == 'app:intake'
        assert AddMember(member=ANA).member == 'u-ana'
        assert TransitionDefinition(from_state='a' * 32, to_state='b' * 32, by=[COMMITTEE]).by == ['group:g-1']
        assert Approver(kind='group', id=COMMITTEE).id == 'g-1'
        assert Approver(kind='person', id=ANA).id == 'u-ana'
        assert Approver(kind='app', id=BOT).id == 'intake'

    def test_documents_are_sent_by_their_slugs(self):
        assert BulkDelete(slugs=[DOC, 's-2']).slugs == ['s-1', 's-2']
        assert RelationDeclaration(type='mitigates', target=DOC).target == 's-1'
        access = BulkDocumentAccess(slug=DOC, readers=[COMMITTEE], writers=[ANA])
        assert (access.slug, access.readers, access.writers) == ('s-1', ['group:g-1'], ['u-ana'])

    def test_a_watch_s_documents_are_named_by_their_id_or_a_published_document_s_slug(self):
        event = WatchEventView(
            seq=1, at='2026-12-20T09:00:00Z', watch_id='w-1', event='entering', document_id='d-9', slug='s-9', n=1
        )

        assert NewWatch(name='x', document_ids=[event, DOC, 'd-2']).document_ids == ['d-9', 's-1', 'd-2']

    def test_a_string_is_sent_as_it_is(self):
        watch = NewWatch(name='x', project_id='p-9', type_id='t-9', notify=['group:g-9', 'role:admin'])

        assert (watch.project_id, watch.type_id, watch.notify) == ('p-9', 't-9', ['group:g-9', 'role:admin'])

    def test_a_thing_with_no_id_is_refused_as_a_validation_error(self):
        with pytest.raises(ValidationError, match='has no type_id or id'):
            NewWatch(name='x', type_id=object())
        with pytest.raises(ValidationError, match='names nobody'):
            AccessRuleInput(who=object(), grants='read')

    def test_an_answer_keeps_its_strings(self):
        assert WatchView.model_validate(WATCH).type_id == 't-1'


class TestInAPath:
    async def test_a_group_a_type_a_project_and_a_watch_stand_for_their_ids(self):
        service = Service({'id': 'g-1', 'project_id': 'p-1', 'name': 'committee', 'members': []})
        doc_chain = service.client()

        await doc_chain.add_group_member(COMMITTEE, AddMember(member=ANA))
        await doc_chain.remove_group_member(COMMITTEE, BOT)
        await doc_chain.create_group(REGISTER, GroupName(name='reviewers'))
        service.answer = {'types': []}
        await doc_chain.list_types(REGISTER)
        service.answer = WATCH
        await doc_chain.watches.pause(WatchView.model_validate(WATCH))

        assert [r.url.path for r in service.seen] == [
            '/v1/docchain/groups/g-1/members',
            '/v1/docchain/groups/g-1/members/app:intake',
            '/v1/docchain/projects/p-1/groups',
            '/v1/docchain/projects/p-1/types',
            '/v1/docchain/watches/w-1/pause',
        ]
        assert json.loads(service.seen[0].content) == {'member': 'u-ana'}

    async def test_a_document_stands_for_its_slug(self):
        service = Service({'people': []})

        await service.client().chain.who_has_access(DOC)

        assert service.seen[0].url.path == '/v1/docchain/shared/s-1/who-has-access'

    async def test_in_a_query_too(self):
        service = Service({'hits': []})

        await service.client().graph.search(q='rollback', project_id=REGISTER)

        assert service.seen[0].url.params['project_id'] == 'p-1'


class TestTheHelpers:
    def test_each_takes_a_string_or_a_thing(self):
        assert id_of(RISK, 'type_id') == 't-1'
        assert id_of(REGISTER, 'project_id') == 'p-1'
        assert id_of('p-2', 'project_id') == 'p-2'
        assert slug_of(DOC) == 's-1'
        assert subject_of(COMMITTEE) == 'group:g-1'

    def test_each_says_what_is_missing(self):
        with pytest.raises(TypeError, match='has no slug'):
            slug_of(COMMITTEE)


class TestTheBiExport:
    async def test_its_configuration_names_the_type_and_field_by_the_things(self):
        service = Service({'config': {'types': []}, 'version': 2})
        impact = FieldDefinitionOutput.model_construct(id='f' * 32, name='impact')

        await service.client().bi.set_config(
            BiConfigChange(
                config=BiConfigInput(
                    types=[
                        BiTypeConfigInput(
                            type_id=RISK,
                            exclude_fields=['notes'],
                            column_names=[BiColumnName(field_id=impact, column='impact')],
                            relation_columns=[
                                BiRelationColumn(type='mitigates', column='mitigated_by', direction='in')
                            ],
                        )
                    ]
                ),
                if_version=1,
            )
        )

        request = service.seen[0]
        sent = json.loads(request.content)
        assert (request.method, request.url.path) == ('PUT', '/v1/docchain/bi/config')
        typed = sent['config']['types'][0]
        assert typed['type_id'] == 't-1' and typed['column_names'][0]['field_id'] == 'f' * 32
        assert typed['relation_columns'][0] == {'type': 'mitigates', 'column': 'mitigated_by', 'direction': 'in'}
        assert sent['if_version'] == 1


class TestTypesWatchesAndDeletedDocuments:
    def test_a_field_s_writers_and_a_choice_s_details_take_the_things(self):
        field = FieldDefinitionInput(
            name='rating',
            type='choice',
            choices=['a', 'b'],
            choice_details=[ChoiceDetailInput(key='b', label='Bad', value=5, retired=True)],
            writers=[BOT, COMMITTEE, ANA],
        )

        assert field.writers == ['app:intake', 'group:g-1', 'u-ana']
        assert field.choice_details[0].retired

    async def test_a_watch_of_changes_and_resolving_ids_go_on_the_wire(self):
        service = Service({'documents': []})

        await service.client().resolve_documents(ResolveDocuments(ids=['d-1', 'd-2']))
        NewWatch(name='Updated', type_id=RISK, fires='changed', fields=['impact'], skip_actor=True)

        request = service.seen[0]
        assert (request.method, request.url.path) == ('POST', '/v1/docchain/documents/resolve')
        assert json.loads(request.content) == {'ids': ['d-1', 'd-2']}


class TestStagesQueriesAndComputedFields:
    def test_a_stage_names_its_approvers_by_the_things(self):
        stage = ApprovalStageInput(name='Review', approvers=[Approver(kind='group', id=COMMITTEE)])

        assert stage.approvers[0].id == 'g-1'

    async def test_a_saved_query_is_saved_and_run_on_its_project(self):
        service = Service(
            {
                'name': 'q',
                'project_id': 'p-1',
                'description': '',
                'cypher': 'x',
                'parameters': {},
                'version': 1,
                'updated_by': '',
                'updated_at': '2026-12-20T00:00:00Z',
            }
        )
        doc_chain = service.client()

        await doc_chain.graph.save_query(
            REGISTER, 'high_risks', SavedQuery(cypher='MATCH (r) RETURN r', parameters={'at': 4})
        )
        await doc_chain.graph.run_query(REGISTER, 'high_risks', RunSavedQuery(parameters={'at': 5}))

        paths = [(r.method, r.url.path) for r in service.seen]
        assert paths == [
            ('PUT', '/v1/docchain/projects/p-1/queries/high_risks'),
            ('POST', '/v1/docchain/projects/p-1/queries/high_risks/run'),
        ]

    def test_a_computed_field_is_defined_by_its_expression(self):
        field = FieldDefinitionInput(name='score', type='computed', expression='impact * 2', result='number')

        assert (field.type, field.expression, field.result) == ('computed', 'impact * 2', 'number')


class TestFixedValuesAreEnums:
    def test_an_answer_s_value_is_read_as_its_enum_member(self):
        decided = VersionDecision.model_validate({'n': 1, 'state': 'approved'})

        assert decided.state is DecisionState.APPROVED and decided.state == 'approved'

    def test_a_request_takes_the_member_or_its_string_and_sends_the_string(self):
        by_member = FieldDefinitionInput(
            name='score', type=FieldType.COMPUTED, expression='a', result=ComputedResult.TEXT
        )
        by_string = FieldDefinitionInput(name='score', type='computed', expression='a', result='text')

        assert by_member == by_string
        assert by_member.model_dump(mode='json')['type'] == 'computed'
