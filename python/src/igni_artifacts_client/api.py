"""Every operation of the client API, one async method each.

GENERATED from openapi.json by tools/codegen.py; do not edit.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from datetime import datetime
from typing import Any
from urllib.parse import quote

from igni_artifacts_client.models import (
    AccessAsks,
    AddMember,
    AppendAccepted,
    AppendVersion,
    ApprovalPolicy,
    AskForAccess,
    BindFolder,
    BlockedBy,
    BulkAccess,
    BulkAccessDone,
    BulkDelete,
    BulkDeleted,
    BulkDocuments,
    BulkDocumentsDone,
    BulkVersions,
    BulkVersionsDone,
    ChainReport,
    ChangeType,
    Colleagues,
    CommentList,
    CommentRow,
    CreateFolder,
    CreateProject,
    CypherAnswer,
    DecideEdge,
    DecisionReason,
    DocumentAccessLog,
    DocumentAccessView,
    DocumentDecisions,
    DocumentRoster,
    DocumentTree,
    DocumentType,
    DraftPublished,
    DraftState,
    DueDecisions,
    EdgeEvidence,
    EdgeReview,
    Folder,
    FolderProject,
    FolderRow,
    GrantView,
    GraphCypherAnswers,
    GraphCypherBatch,
    GraphCypherQuery,
    Group,
    GroupHistory,
    GroupList,
    GroupName,
    HoldHistory,
    HoldReleased,
    HoldView,
    Impact,
    Lineage,
    LineageEdge,
    LockedDocument,
    MentionOptions,
    MetadataSchema,
    Move,
    NewWatch,
    OrganisationApps,
    OwnerTransferred,
    Passages,
    PlaceDocument,
    PlaceHold,
    PostComment,
    PostReply,
    ProjectDocuments,
    ProjectLinks,
    ProjectList,
    ProjectRelations,
    ProjectRow,
    ProjectStatus,
    Readiness,
    Recipients,
    RelationDecision,
    RelationEdges,
    RelationRow,
    RelationVocabulary,
    Repin,
    ResolveComment,
    SaveDraft,
    SearchResults,
    SettleAsk,
    SharedDocumentList,
    SharedDocumentPublish,
    SharedDocumentPublished,
    StaleQueue,
    StaleTree,
    TransferOwner,
    TypeDefinitionInput,
    TypedFields,
    TypeHistory,
    TypeList,
    UpdateFolder,
    VersionList,
    VersionRow,
    WatchChange,
    WatchesView,
    WatchEventsView,
    WatchSettingsChange,
    WatchSettingsView,
    WatchView,
    WebhookSecret,
    WebhookSet,
    WriterGrant,
)


def _segment(value: object) -> str:
    """One path segment, encoded."""
    return quote(str(value), safe='')


class ChainApi:
    """`chain`: A document's chain: its versions, sources, holds, drafts and staleness."""

    def __init__(self, call: Callable[..., Awaitable[Any]]) -> None:
        self._call = call

    async def access_log(self, slug: str) -> DocumentAccessLog:
        """Who gained or lost access through a rule, a field or a relation, newest first."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/access-log',
            answer=DocumentAccessLog,
        )

    async def append(self, slug: str, body: AppendVersion) -> AppendAccepted:
        """Append a version to a co-authored document"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/versions',
            body=body,
            answer=AppendAccepted,
        )

    async def approve(self, slug: str, n: int, body: DecisionReason) -> DocumentDecisions:
        """Approve one version"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/versions/{_segment(n)}/approve',
            body=body,
            answer=DocumentDecisions,
        )

    async def blocked_by(self, slug: str) -> BlockedBy:
        """Every pending, rejected, withdrawn or expired version above this document"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/blocked-by',
            answer=BlockedBy,
        )

    async def clear_approval_policy(self, slug: str) -> DocumentDecisions:
        """This document needs no approval from its next undecided version on"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug)}/approval-policy',
            answer=DocumentDecisions,
        )

    async def decide_source(self, edge_id: str, body: DecideEdge) -> LineageEdge:
        """A person saying yes or no to what the agent proposed."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/edges/{_segment(edge_id)}/decide',
            body=body,
            answer=LineageEdge,
        )

    async def decisions(self, slug: str) -> DocumentDecisions:
        """A document's approval policy, each version's decision state, and every decision"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/decisions',
            answer=DocumentDecisions,
        )

    async def delete(self, slug: str) -> None:
        """Unpublish a shared document."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug)}',
            answer=None,
            kind='none',
        )

    async def drop_draft(self, slug: str) -> None:
        """Throw the edit in progress away: its text was written as a version another way."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug)}/draft',
            answer=None,
            kind='none',
        )

    async def fields(self, slug: str) -> TypedFields:
        """Chain Fields"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/fields',
            answer=TypedFields,
        )

    async def hold(self, slug: str, body: PlaceHold) -> HoldView:
        """Still editing: hold what is built on this document"""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug)}/hold',
            body=body,
            answer=HoldView,
        )

    async def holds(self, slug: str) -> HoldHistory:
        """Every hold and release on this document"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/hold/history',
            answer=HoldHistory,
        )

    async def impact(self, slug: str) -> Impact:
        """Everything that requires this document or was built on it, however far down, with its state"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/impact',
            answer=Impact,
        )

    async def keep_source_review(self, edge_id: str, body: EdgeReview) -> EdgeReview:
        """The verdict the person's own model gave, so reopening the row shows the same one."""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/edges/{_segment(edge_id)}/review',
            body=body,
            answer=EdgeReview,
        )

    async def lineage(self, slug: str, *, n: int = 0) -> Lineage:
        """Both directions around one version, plus what it quoted."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/lineage',
            params={'n': n},
            answer=Lineage,
        )

    async def move(self, slug: str, body: Move) -> TypedFields:
        """Along one of its type's transitions, by whoever it names; recorded in the document's ledger."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/transitions',
            body=body,
            answer=TypedFields,
        )

    async def page(self, slug: str) -> str:
        """Read a published document, if you are allowed to."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}',
            answer=None,
            kind='text',
        )

    async def passages(self, slug: str) -> Passages:
        """The head version's passages, with the ids search would show for them."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/passages',
            answer=Passages,
        )

    async def publish_draft(self, slug: str) -> DraftPublished:
        """Turn the draft into a version."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/draft/publish',
            answer=DraftPublished,
        )

    async def read(self, slug: str, *, after: int = 0) -> VersionList:
        """Pull a co-authored chain"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/versions',
            params={'after': after},
            answer=VersionList,
        )

    async def read_draft(self, slug: str) -> DraftState:
        """The unsaved edit in progress, if there is one."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/draft',
            answer=DraftState,
        )

    async def readiness(self, slug: str) -> Readiness:
        """Whether this document is ready to act on, and why not"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/readiness',
            answer=Readiness,
        )

    async def reject(self, slug: str, n: int, body: DecisionReason) -> DocumentDecisions:
        """Reject one version: final for that version"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/versions/{_segment(n)}/reject',
            body=body,
            answer=DocumentDecisions,
        )

    async def release(self, slug: str) -> HoldReleased:
        """Done editing: offer resolution of what is built on this document"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug)}/hold',
            answer=HoldReleased,
        )

    async def repin_source(self, edge_id: str, body: Repin) -> LineageEdge:
        """I have read the change and it is still true." The only thing that takes a document out of the stale
        queue, and deliberately not automatic when a source is appended to — that would assert somebody had
        checked when nobody had.
        """
        return await self._call(
            'POST',
            f'/v1/docchain/shared/edges/{_segment(edge_id)}/repin',
            body=body,
            answer=LineageEdge,
        )

    async def save_draft(self, slug: str, body: SaveDraft) -> None:
        """Write the edit in progress."""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug)}/draft',
            body=body,
            answer=None,
            kind='none',
        )

    async def set_approval_policy(self, slug: str, body: ApprovalPolicy) -> DocumentDecisions:
        """Set who approves this document, and how many must agree"""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug)}/approval-policy',
            body=body,
            answer=DocumentDecisions,
        )

    async def set_writers(self, slug: str, body: WriterGrant) -> WriterGrant:
        """Owner only, and a full replacement of the list."""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug)}/writers',
            body=body,
            answer=WriterGrant,
        )

    async def source_evidence(self, edge_id: str) -> EdgeEvidence:
        """What this edge is believed *on*, rather than who believed it."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/edges/{_segment(edge_id)}/evidence',
            answer=EdgeEvidence,
        )

    async def source_review(self, edge_id: str) -> EdgeReview | None:
        """`null` when nobody has asked."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/edges/{_segment(edge_id)}/review',
            answer=EdgeReview | None,
        )

    async def stale(self, *, limit: int = 50) -> StaleQueue:
        """One person's work queue, furthest behind first."""
        return await self._call(
            'GET',
            '/v1/docchain/stale',
            params={'limit': limit},
            answer=StaleQueue,
        )

    async def staleness(self, slug: str, *, whole: bool = False) -> StaleTree:
        """With `whole`, every tree joined to this document's: the chain a whole-tree run fixes, in one read."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/staleness',
            params={'whole': whole},
            answer=StaleTree,
        )

    async def start(self, body: SharedDocumentPublish) -> SharedDocumentPublished:
        """Publish a rendered document snapshot and get its shareable URL."""
        return await self._call(
            'POST',
            '/v1/docchain/shared',
            body=body,
            answer=SharedDocumentPublished,
        )

    async def transfer(self, slug: str, body: TransferOwner) -> OwnerTransferred:
        """Hand a document to somebody else in its organisation."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/owner',
            body=body,
            answer=OwnerTransferred,
        )

    async def verify(self, slug: str) -> ChainReport:
        """Verify a document's version history against its hash chain"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/chain',
            answer=ChainReport,
        )

    async def version(self, slug: str, n: int) -> VersionRow:
        """One version's text, for whoever may open the document."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/versions/{_segment(n)}',
            answer=VersionRow,
        )

    async def who_has_access(self, slug: str) -> DocumentAccessView:
        """Everyone with access to the document by name, group, role, field, rule or relation, and why."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/who-has-access',
            answer=DocumentAccessView,
        )

    async def withdraw(self, slug: str, n: int, body: DecisionReason) -> DocumentDecisions:
        """Withdraw your approval of one version; it is withdrawn when withdrawals meet the rule"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/versions/{_segment(n)}/withdraw',
            body=body,
            answer=DocumentDecisions,
        )


class GraphApi:
    """`graph`: The documents graph: Cypher, search, relations and paths."""

    def __init__(self, call: Callable[..., Awaitable[Any]]) -> None:
        self._call = call

    async def cypher(self, body: GraphCypherQuery) -> CypherAnswer:
        """Run your own read-only Cypher over the documents you may open, in one project or all of them"""
        return await self._call(
            'POST',
            '/v1/docchain/graph/cypher',
            body=body,
            answer=CypherAnswer,
        )

    async def cypher_many(self, body: GraphCypherBatch) -> GraphCypherAnswers:
        """What a dashboard asks: each query as `graph_cypher` would answer it, but what the caller may see is
        worked out once for all of them, in one transaction.
        """
        return await self._call(
            'POST',
            '/v1/docchain/graph/cypher/many',
            body=body,
            answer=GraphCypherAnswers,
        )

    async def decide_relation(self, relation_id: str, body: RelationDecision) -> RelationRow:
        """By whoever may write its source document; outside the version's hash, as a derivation edge's judgement
        is.
        """
        return await self._call(
            'POST',
            f'/v1/docchain/relations/{_segment(relation_id)}/decision',
            body=body,
            answer=RelationRow,
        )

    async def path(self, *, from_: str, to: str, type: list[str] | None = None) -> RelationEdges:
        """The chain of fewest relations between two documents (weighed routes: Cypher over RELATES)"""
        return await self._call(
            'GET',
            '/v1/docchain/relations/path',
            params={'from': from_, 'to': to, 'type': type},
            answer=RelationEdges,
        )

    async def project_links(self, project_id: str) -> ProjectLinks:
        """What each document's current version was built on: the project's graph without one read per document."""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(project_id)}/links',
            answer=ProjectLinks,
        )

    async def project_relations(self, project_id: str) -> ProjectRelations:
        """What each document's head declares, proposed ones included: the project's graph without one read per
        document.
        """
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(project_id)}/relations',
            answer=ProjectRelations,
        )

    async def relations(
        self,
        slug: str,
        *,
        type: list[str] | None = None,
        depth: int = 1,
        direction: str = 'out',
        include_candidates: bool = False,
    ) -> RelationEdges:
        """A document's typed relations, walked by type and depth"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/relations',
            params={'type': type, 'depth': depth, 'direction': direction, 'include_candidates': include_candidates},
            answer=RelationEdges,
        )

    async def search(self, *, q: str, project_id: str, limit: int = 10, meta: list[str] | None = None) -> SearchResults:
        """Find passages by meaning across the documents you can open."""
        return await self._call(
            'GET',
            '/v1/docchain/shared/search',
            params={'q': q, 'limit': limit, 'project_id': project_id, 'meta': meta},
            answer=SearchResults,
        )

    async def set_relation_types(self, project_id: str, body: RelationVocabulary) -> ProjectRow:
        """By the project's creator or an organisation's admin: the types bind everybody who files in it."""
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(project_id)}/relation-types',
            body=body,
            answer=ProjectRow,
        )

    async def similar(self, slug: str, *, limit: int = 10) -> SearchResults:
        """Documents closest in meaning to this one, among those you can open."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/similar',
            params={'limit': limit},
            answer=SearchResults,
        )


class WatchesApi:
    """`watches`: Watches: conditions over documents, and the events that tell whom they name."""

    def __init__(self, call: Callable[..., Awaitable[Any]]) -> None:
        self._call = call

    async def create(self, body: NewWatch) -> WatchView:
        """It fires from now on: the documents that already meet it are recorded, not announced."""
        return await self._call(
            'POST',
            '/v1/docchain/watches',
            body=body,
            answer=WatchView,
        )

    async def delete(self, watch_id: str) -> None:
        """Remove a watch"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/watches/{_segment(watch_id)}',
            answer=None,
            kind='none',
        )

    async def events(self, *, after: int = 0, limit: int = 200) -> WatchEventsView:
        """The events after your cursor that name you — you, a group you are in now, your role, or anyone with
        access — on a document you may read now; oldest first.
        """
        return await self._call(
            'GET',
            '/v1/docchain/watches/events',
            params={'after': after, 'limit': limit},
            answer=WatchEventsView,
        )

    async def get(self, watch_id: str) -> WatchView:
        """One of your watches"""
        return await self._call(
            'GET',
            f'/v1/docchain/watches/{_segment(watch_id)}',
            answer=WatchView,
        )

    async def list(self) -> WatchesView:
        """Your watches"""
        return await self._call(
            'GET',
            '/v1/docchain/watches',
            answer=WatchesView,
        )

    async def pause(self, watch_id: str) -> WatchView:
        """Stop a watch firing"""
        return await self._call(
            'POST',
            f'/v1/docchain/watches/{_segment(watch_id)}/pause',
            answer=WatchView,
        )

    async def recipients(self, watch_id: str, seq: int, *, after: str = '', limit: int = 1000) -> Recipients:
        """For an event whose webhook said `recipients_more`: the people it tells now, in user id order."""
        return await self._call(
            'GET',
            f'/v1/docchain/watches/{_segment(watch_id)}/events/{_segment(seq)}/recipients',
            params={'after': after, 'limit': limit},
            answer=Recipients,
        )

    async def remove_webhook(self, watch_id: str) -> None:
        """Stop sending a watch's events to a URL"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/watches/{_segment(watch_id)}/webhook',
            answer=None,
            kind='none',
        )

    async def resume(self, watch_id: str) -> WatchView:
        """It fires from now on: what changed while it was paused is recorded, not announced."""
        return await self._call(
            'POST',
            f'/v1/docchain/watches/{_segment(watch_id)}/resume',
            answer=WatchView,
        )

    async def set_settings(self, body: WatchSettingsChange) -> WatchSettingsView:
        """An organisation admin's to set."""
        return await self._call(
            'PUT',
            '/v1/docchain/watches/settings',
            body=body,
            answer=WatchSettingsView,
        )

    async def set_webhook(self, watch_id: str, body: WebhookSet) -> WebhookSecret:
        """Signed batches of its events, sent after the writes that made them, retried until taken."""
        return await self._call(
            'PUT',
            f'/v1/docchain/watches/{_segment(watch_id)}/webhook',
            body=body,
            answer=WebhookSecret,
        )

    async def settings(self) -> WatchSettingsView:
        """The organisation's settings for watches"""
        return await self._call(
            'GET',
            '/v1/docchain/watches/settings',
            answer=WatchSettingsView,
        )

    async def update(self, watch_id: str, body: WatchChange) -> WatchView:
        """A changed condition fires from now on, as a new watch does: what meets it is recorded, not announced."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/watches/{_segment(watch_id)}',
            body=body,
            answer=WatchView,
        )


class DocChainApi:
    """Every operation of the client API; the client provides `_call`."""

    chain: ChainApi
    graph: GraphApi
    watches: WatchesApi

    async def _call(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        body: Any = None,
        answer: Any = None,
        kind: str = 'json',
    ) -> Any:
        raise NotImplementedError

    async def add_group_member(self, group_id: str, body: AddMember) -> Group:
        """Add Group Member"""
        return await self._call(
            'POST',
            f'/v1/docchain/groups/{_segment(group_id)}/members',
            body=body,
            answer=Group,
        )

    async def ask_for_access(self, slug: str, body: AskForAccess) -> LockedDocument:
        """Ask to be let into a document — for yourself or a colleague."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/access',
            body=body,
            answer=LockedDocument,
        )

    async def bind_folder(self, body: BindFolder) -> FolderProject:
        """Join this folder to a project"""
        return await self._call(
            'PUT',
            '/v1/docchain/projects/folders',
            body=body,
            answer=FolderProject,
        )

    async def bulk_access(self, body: BulkAccess) -> BulkAccessDone:
        """Up to 1,000 documents, as one change."""
        return await self._call(
            'PUT',
            '/v1/docchain/bulk/access',
            body=body,
            answer=BulkAccessDone,
        )

    async def bulk_delete(self, body: BulkDelete) -> BulkDeleted:
        """Up to 1,000 of the caller's documents, as one change."""
        return await self._call(
            'POST',
            '/v1/docchain/bulk/delete',
            body=body,
            answer=BulkDeleted,
        )

    async def bulk_documents(self, project_id: str, body: BulkDocuments) -> BulkDocumentsDone:
        """Up to 1,000 documents into one project, as one change."""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(project_id)}/bulk/documents',
            body=body,
            answer=BulkDocumentsDone,
        )

    async def bulk_versions(self, body: BulkVersions) -> BulkVersionsDone:
        """Up to 1,000 versions, as one change: each as a single write would be, against its own `base_n`."""
        return await self._call(
            'POST',
            '/v1/docchain/bulk/versions',
            body=body,
            answer=BulkVersionsDone,
        )

    async def change_type(self, type_id: str, body: ChangeType) -> DocumentType:
        """Add, rename, change or remove fields."""
        return await self._call(
            'PUT',
            f'/v1/docchain/types/{_segment(type_id)}',
            body=body,
            answer=DocumentType,
        )

    async def colleagues(self, *, q: str = '') -> Colleagues:
        """People this account could share something with."""
        return await self._call(
            'GET',
            '/v1/colleagues',
            params={'q': q},
            answer=Colleagues,
        )

    async def create_folder(self, body: CreateFolder, *, project_id: str = '') -> FolderRow:
        """Make a folder, at top level or inside a folder or document."""
        return await self._call(
            'POST',
            '/v1/docchain/shared/folders',
            params={'project_id': project_id},
            body=body,
            answer=FolderRow,
        )

    async def create_group(self, project_id: str, body: GroupName) -> Group:
        """Create Group"""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(project_id)}/groups',
            body=body,
            answer=Group,
        )

    async def create_project(self, body: CreateProject) -> ProjectRow:
        """409 with the existing project when the name is taken, case aside: the caller offers to join it."""
        return await self._call(
            'POST',
            '/v1/docchain/projects',
            body=body,
            answer=ProjectRow,
        )

    async def create_type(self, project_id: str, body: TypeDefinitionInput) -> DocumentType:
        """Create Type"""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(project_id)}/types',
            body=body,
            answer=DocumentType,
        )

    async def decisions_due(
        self,
        *,
        before: datetime | None = None,
        project_id: str = '',
        approver: str = '',
    ) -> DueDecisions:
        """What awaits a decision, and approvals that expire, across the documents you may open"""
        return await self._call(
            'GET',
            '/v1/docchain/decisions/due',
            params={'before': before, 'project_id': project_id, 'approver': approver},
            answer=DueDecisions,
        )

    async def delete_folder(self, folder_id: str) -> None:
        """Remove a folder."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/folders/{_segment(folder_id)}',
            answer=None,
            kind='none',
        )

    async def delete_group(self, group_id: str) -> None:
        """Refused while a document of the project or one of its types still names it."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/groups/{_segment(group_id)}',
            answer=None,
            kind='none',
        )

    async def delete_type(self, type_id: str) -> None:
        """Delete Type"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/types/{_segment(type_id)}',
            answer=None,
            kind='none',
        )

    async def document_roster(self, slug: str) -> DocumentRoster:
        """Who this document is shared with."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/people',
            answer=DocumentRoster,
        )

    async def find_projects(self, *, q: str = '', limit: int = 50) -> ProjectList:
        """The organisation's projects, by name"""
        return await self._call(
            'GET',
            '/v1/docchain/projects',
            params={'q': q, 'limit': limit},
            answer=ProjectList,
        )

    async def grant_view(self, slug: str, body: GrantView) -> None:
        """Let one more person read this document."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/audience',
            body=body,
            answer=None,
            kind='none',
        )

    async def group_history(self, group_id: str) -> GroupHistory:
        """Group History"""
        return await self._call(
            'GET',
            f'/v1/docchain/groups/{_segment(group_id)}/history',
            answer=GroupHistory,
        )

    async def list_comments(self, slug: str, *, include_resolved: bool = True) -> CommentList:
        """Read the comments on a shared document"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/comments',
            params={'include_resolved': include_resolved},
            answer=CommentList,
        )

    async def list_documents(self, *, offset: int = 0, limit: int = 50) -> SharedDocumentList:
        """List the documents you have published."""
        return await self._call(
            'GET',
            '/v1/docchain/shared',
            params={'offset': offset, 'limit': limit},
            answer=SharedDocumentList,
        )

    async def list_groups(self, project_id: str) -> GroupList:
        """List Groups"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(project_id)}/groups',
            answer=GroupList,
        )

    async def list_types(self, project_id: str) -> TypeList:
        """List Types"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(project_id)}/types',
            answer=TypeList,
        )

    async def locked_document(self, slug: str) -> LockedDocument:
        """What a document is, for somebody who cannot read it."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/access',
            answer=LockedDocument,
        )

    async def mention_options(self, slug: str, *, q: str = '') -> MentionOptions:
        """People a comment on this document could name."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/mentions',
            params={'q': q},
            answer=MentionOptions,
        )

    async def organisation_apps(self) -> OrganisationApps:
        """The organisation's apps a document could be shared with."""
        return await self._call(
            'GET',
            '/v1/apps',
            answer=OrganisationApps,
        )

    async def place_document(self, slug: str, body: PlaceDocument) -> None:
        """File a document under a folder or another document, or put it away."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/shared/{_segment(slug)}/place',
            body=body,
            answer=None,
            kind='none',
        )

    async def post_comment(self, slug: str, body: PostComment) -> CommentRow:
        """Comment on a version of a shared document"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/comments',
            body=body,
            answer=CommentRow,
        )

    async def project_documents(
        self,
        project_id: str,
        *,
        name: str = '',
        ref: str = '',
        meta: list[str] | None = None,
        limit: int = 1000,
        after: str = '',
    ) -> ProjectDocuments:
        """By title, a page at a time: follow `next` until it is empty."""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(project_id)}/documents',
            params={'name': name, 'ref': ref, 'meta': meta, 'limit': limit, 'after': after},
            answer=ProjectDocuments,
        )

    async def project_status(self, project_id: str) -> ProjectStatus:
        """A project's header"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(project_id)}/status',
            answer=ProjectStatus,
        )

    async def read_group(self, group_id: str) -> Group:
        """Read Group"""
        return await self._call(
            'GET',
            f'/v1/docchain/groups/{_segment(group_id)}',
            answer=Group,
        )

    async def read_project(self, project_id: str) -> ProjectRow:
        """One project"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(project_id)}',
            answer=ProjectRow,
        )

    async def read_type(self, type_id: str) -> DocumentType:
        """Read Type"""
        return await self._call(
            'GET',
            f'/v1/docchain/types/{_segment(type_id)}',
            answer=DocumentType,
        )

    async def remove_group_member(self, group_id: str, member: str) -> Group:
        """They lose what the group gave them at once: groups are read on every request."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/groups/{_segment(group_id)}/members/{_segment(member)}',
            answer=Group,
        )

    async def rename_group(self, group_id: str, body: GroupName) -> Group:
        """Rename Group"""
        return await self._call(
            'PUT',
            f'/v1/docchain/groups/{_segment(group_id)}',
            body=body,
            answer=Group,
        )

    async def reply_to_comment(self, comment_id: str, body: PostReply) -> CommentRow:
        """Keyed on the comment, not on the document's slug."""
        return await self._call(
            'POST',
            f'/v1/docchain/comments/{_segment(comment_id)}/replies',
            body=body,
            answer=CommentRow,
        )

    async def resolve_comment(self, comment_id: str, body: ResolveComment) -> CommentRow:
        """Owner only — adjudicating a comment is the owner's call."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/comments/{_segment(comment_id)}',
            body=body,
            answer=CommentRow,
        )

    async def resolve_folder(self, body: Folder) -> FolderProject:
        """`bound`, `joined` (its remote is bound to exactly one project, so it is now too), `choose` or
        `unbound`.
        """
        return await self._call(
            'POST',
            '/v1/docchain/projects/folders/resolve',
            body=body,
            answer=FolderProject,
        )

    async def set_metadata_schema(self, project_id: str, body: MetadataSchema) -> ProjectRow:
        """By the project's creator or an organisation's admin: the keys bind everybody who files in it."""
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(project_id)}/metadata-schema',
            body=body,
            answer=ProjectRow,
        )

    async def settle_ask(self, slug: str, request_id: str, body: SettleAsk) -> None:
        """Let them in, or do not."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug)}/access-requests/{_segment(request_id)}',
            body=body,
            answer=None,
            kind='none',
        )

    async def sync_comments(self, *, since: str | None = None, limit: int = 500) -> CommentList:
        """The local client's pull, for projecting comments into its graph."""
        return await self._call(
            'GET',
            '/v1/docchain/comments/sync',
            params={'since': since, 'limit': limit},
            answer=CommentList,
        )

    async def tree(self, *, include_archived: bool = False, project_id: str = '') -> DocumentTree:
        """The folders and documents you have, as one tree."""
        return await self._call(
            'GET',
            '/v1/docchain/shared/tree',
            params={'include_archived': include_archived, 'project_id': project_id},
            answer=DocumentTree,
        )

    async def type_history(self, type_id: str) -> TypeHistory:
        """Type History"""
        return await self._call(
            'GET',
            f'/v1/docchain/types/{_segment(type_id)}/history',
            answer=TypeHistory,
        )

    async def unbind_folder(self, *, machine_id: str, path: str) -> None:
        """Leave the project this folder is in"""
        return await self._call(
            'DELETE',
            '/v1/docchain/projects/folders',
            params={'machine_id': machine_id, 'path': path},
            answer=None,
            kind='none',
        )

    async def update_folder(self, folder_id: str, body: UpdateFolder) -> FolderRow:
        """Rename, move or archive a folder."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/shared/folders/{_segment(folder_id)}',
            body=body,
            answer=FolderRow,
        )

    async def waiting_on(self, slug: str) -> AccessAsks:
        """Who is waiting to be let into this document."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug)}/access-requests',
            answer=AccessAsks,
        )
