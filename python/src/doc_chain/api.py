"""Every operation of the client API, one async method each.

GENERATED from openapi.json by tools/codegen.py; do not edit.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime
from typing import Any
from urllib.parse import quote

from doc_chain.lines import Lines
from doc_chain.models import (
    AccessAsks,
    AddMember,
    AppendAccepted,
    AppendVersion,
    ApprovalPolicyInput,
    AskForAccess,
    BiAppGrants,
    BiConfigChange,
    BiConfigView,
    BiLimitsInput,
    BiLogin,
    BiLoginChange,
    BiLoginCreate,
    BiLoginHistory,
    BiLoginList,
    BiLoginView,
    BindFolder,
    BiStatus,
    BiView,
    BiViewChange,
    BlockedBy,
    BulkAccess,
    BulkAccessDone,
    BulkDelete,
    BulkDeleted,
    BulkDocuments,
    BulkDocumentsDone,
    BulkMoves,
    BulkMovesDone,
    BulkVersions,
    BulkVersionsDone,
    Carrying,
    CarryingView,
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
    DefinedType,
    DeletedDocuments,
    DeletedSlugs,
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
    ErasedDocuments,
    ExportAsked,
    ExportPage,
    ExportStarted,
    FieldLibrary,
    FileLink,
    FileList,
    FileRow,
    FileStoreStatus,
    Folder,
    FolderProject,
    FolderRow,
    GrantView,
    GraphConnection,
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
    KnownFiles,
    Libraries,
    LibraryField,
    LibraryFieldChange,
    LibraryView,
    Lineage,
    LineageEdge,
    LockedDocument,
    MayAnswer,
    MayAsked,
    MentionOptions,
    MetadataSchema,
    Move,
    NewFile,
    NewFileStore,
    NewLibrary,
    NewRelease,
    NewReplica,
    NewWatch,
    OfferedLibrary,
    OrganisationApps,
    OrganisationStorage,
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
    PurgeAnswer,
    Readiness,
    Recipients,
    RelationDecision,
    RelationEdges,
    RelationRow,
    RelationVocabulary,
    ReleaseView,
    Repin,
    ResolveComment,
    ResolvedDocuments,
    ResolveDocuments,
    RunSavedQuery,
    SavedQueries,
    SavedQuery,
    SavedQueryAnswers,
    SavedQueryBatch,
    SavedQuerySavers,
    SavedQueryView,
    SaveDraft,
    SearchResults,
    SettleAsk,
    SharedDocumentList,
    SharedDocumentPublish,
    SharedDocumentPublished,
    SqlAnswers,
    SqlBatch,
    SqlQuery,
    StaleQueue,
    StaleTree,
    StorageReplicas,
    TransferOwner,
    TypeDefinitionInput,
    TypedFields,
    TypeHistory,
    TypeList,
    UndeletedDocuments,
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
from doc_chain.refs import Ref, Slug, Subject, id_of, slug_of, subject_of


def _segment(value: object) -> str:
    """One path segment, encoded."""
    return quote(str(value), safe='')


class ChainApi:
    """`chain`: A document's chain: its versions, sources, holds, drafts and staleness."""

    def __init__(self, call: Callable[..., Any]) -> None:
        self._call = call

    async def access_log(self, slug: Slug) -> DocumentAccessLog:
        """Who gained or lost access through a rule, a field or a relation, newest first."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/access-log',
            answer=DocumentAccessLog,
        )

    async def append(self, slug: Slug, body: AppendVersion) -> AppendAccepted:
        """Append a version to a co-authored document"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/versions',
            body=body,
            answer=AppendAccepted,
        )

    async def approve(self, slug: Slug, n: int, body: DecisionReason) -> DocumentDecisions:
        """Approve one version"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/versions/{_segment(n)}/approve',
            body=body,
            answer=DocumentDecisions,
        )

    async def blocked_by(self, slug: Slug) -> BlockedBy:
        """Every pending, rejected, withdrawn or expired version above this document"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/blocked-by',
            answer=BlockedBy,
        )

    async def clear_approval_policy(self, slug: Slug) -> DocumentDecisions:
        """This document needs no approval from its next undecided version on"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/approval-policy',
            answer=DocumentDecisions,
        )

    async def decide_source(self, edge_id: Ref, body: DecideEdge) -> LineageEdge:
        """A person saying yes or no to what the agent proposed."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/edges/{_segment(id_of(edge_id, "edge_id"))}/decide',
            body=body,
            answer=LineageEdge,
        )

    async def decisions(self, slug: Slug) -> DocumentDecisions:
        """A document's approval policy, each version's decision state, and every decision"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/decisions',
            answer=DocumentDecisions,
        )

    async def delete(self, slug: Slug) -> None:
        """Mark a document deleted: out of every read, every version kept, until undeleted or purged."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}',
            answer=None,
            kind='none',
        )

    async def deleted(
        self,
        *,
        limit: int = 100,
        before: datetime | None = None,
        type_id: Ref = '',
        project_id: Ref = '',
    ) -> DeletedDocuments:
        """Documents marked deleted that the caller may undelete or purge, the latest first"""
        return await self._call(
            'GET',
            '/v1/docchain/deleted',
            params={
                'limit': limit,
                'before': before,
                'type_id': id_of(type_id, 'type_id'),
                'project_id': id_of(project_id, 'project_id'),
            },
            answer=DeletedDocuments,
        )

    async def drop_draft(self, slug: Slug) -> None:
        """Throw the edit in progress away: its text was written as a version another way."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/draft',
            answer=None,
            kind='none',
        )

    async def fields(self, slug: Slug) -> TypedFields:
        """Chain Fields"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/fields',
            answer=TypedFields,
        )

    async def hold(self, slug: Slug, body: PlaceHold) -> HoldView:
        """Still editing: hold what is built on this document"""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/hold',
            body=body,
            answer=HoldView,
        )

    async def holds(self, slug: Slug) -> HoldHistory:
        """Every hold and release on this document"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/hold/history',
            answer=HoldHistory,
        )

    async def impact(self, slug: Slug) -> Impact:
        """Everything that requires this document or was built on it, however far down, with its state"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/impact',
            answer=Impact,
        )

    async def keep_source_review(self, edge_id: Ref, body: EdgeReview) -> EdgeReview:
        """The verdict the person's own model gave, so reopening the row shows the same one."""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/edges/{_segment(id_of(edge_id, "edge_id"))}/review',
            body=body,
            answer=EdgeReview,
        )

    async def lineage(self, slug: Slug, *, n: int = 0) -> Lineage:
        """Both directions around one version, plus what it quoted."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/lineage',
            params={'n': n},
            answer=Lineage,
        )

    async def move(self, slug: Slug, body: Move) -> TypedFields:
        """Along one of its type's transitions, by whoever it names; recorded in the document's ledger."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/transitions',
            body=body,
            answer=TypedFields,
        )

    async def page(self, slug: Slug) -> str:
        """Read a published document, if you are allowed to."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}',
            answer=None,
            kind='text',
        )

    async def passages(self, slug: Slug) -> Passages:
        """The head version's passages, with the ids search would show for them."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/passages',
            answer=Passages,
        )

    async def publish_draft(self, slug: Slug) -> DraftPublished:
        """Turn the draft into a version."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/draft/publish',
            answer=DraftPublished,
        )

    async def purge(self, slug: Slug, *, with_dependents: bool = False, dry_run: bool = False) -> PurgeAnswer:
        """Refused (409) while anything blocks it, naming each; a dry run answers what would be purged, in order,
        or what blocks it, and removes nothing.
        """
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/purge',
            params={'with_dependents': with_dependents, 'dry_run': dry_run},
            answer=PurgeAnswer,
        )

    async def purge_many(
        self,
        body: DeletedSlugs,
        *,
        with_dependents: bool = False,
        dry_run: bool = False,
    ) -> PurgeAnswer:
        """Refused (409) while anything blocks any of them, naming each; a dry run answers what would be purged,
        ends first, or what blocks it, and removes nothing.
        """
        return await self._call(
            'POST',
            '/v1/docchain/deleted/purge',
            params={'with_dependents': with_dependents, 'dry_run': dry_run},
            body=body,
            answer=PurgeAnswer,
        )

    async def read(self, slug: Slug, *, after: int = 0) -> VersionList:
        """Pull a co-authored chain"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/versions',
            params={'after': after},
            answer=VersionList,
        )

    async def read_draft(self, slug: Slug) -> DraftState:
        """The unsaved edit in progress, if there is one."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/draft',
            answer=DraftState,
        )

    async def readiness(self, slug: Slug) -> Readiness:
        """Whether this document is ready to act on, and why not"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/readiness',
            answer=Readiness,
        )

    async def reject(self, slug: Slug, n: int, body: DecisionReason) -> DocumentDecisions:
        """Reject one version: final for that version"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/versions/{_segment(n)}/reject',
            body=body,
            answer=DocumentDecisions,
        )

    async def release(self, slug: Slug) -> HoldReleased:
        """Done editing: offer resolution of what is built on this document"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/hold',
            answer=HoldReleased,
        )

    async def repin_source(self, edge_id: Ref, body: Repin) -> LineageEdge:
        """I have read the change and it is still true." The only thing that takes a document out of the stale
        queue, and deliberately not automatic when a source is appended to — that would assert somebody had
        checked when nobody had.
        """
        return await self._call(
            'POST',
            f'/v1/docchain/shared/edges/{_segment(id_of(edge_id, "edge_id"))}/repin',
            body=body,
            answer=LineageEdge,
        )

    async def save_draft(self, slug: Slug, body: SaveDraft) -> None:
        """Write the edit in progress."""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/draft',
            body=body,
            answer=None,
            kind='none',
        )

    async def set_approval_policy(self, slug: Slug, body: ApprovalPolicyInput) -> DocumentDecisions:
        """Set who approves this document, and how many must agree"""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/approval-policy',
            body=body,
            answer=DocumentDecisions,
        )

    async def set_writers(self, slug: Slug, body: WriterGrant) -> WriterGrant:
        """Owner only, and a full replacement of the list."""
        return await self._call(
            'PUT',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/writers',
            body=body,
            answer=WriterGrant,
        )

    async def source_evidence(self, edge_id: Ref) -> EdgeEvidence:
        """What this edge is believed *on*, rather than who believed it."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/edges/{_segment(id_of(edge_id, "edge_id"))}/evidence',
            answer=EdgeEvidence,
        )

    async def source_review(self, edge_id: Ref) -> EdgeReview | None:
        """`null` when nobody has asked."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/edges/{_segment(id_of(edge_id, "edge_id"))}/review',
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

    async def staleness(self, slug: Slug, *, whole: bool = False) -> StaleTree:
        """With `whole`, every tree joined to this document's: the chain a whole-tree run fixes, in one read."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/staleness',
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

    async def transfer(self, slug: Slug, body: TransferOwner) -> OwnerTransferred:
        """Hand a document to somebody else in its organisation."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/owner',
            body=body,
            answer=OwnerTransferred,
        )

    async def undelete(self, slug: Slug) -> None:
        """Undelete a document: back as it was, every version and hash the same"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/undelete',
            answer=None,
            kind='none',
        )

    async def undelete_many(self, body: DeletedSlugs) -> UndeletedDocuments:
        """Undelete many documents, each on its own: those refused, and why"""
        return await self._call(
            'POST',
            '/v1/docchain/deleted/undelete',
            body=body,
            answer=UndeletedDocuments,
        )

    async def verify(self, slug: Slug) -> ChainReport:
        """Verify a document's version history against its hash chain"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/chain',
            answer=ChainReport,
        )

    async def version(self, slug: Slug, n: int) -> VersionRow:
        """One version's text, for whoever may open the document."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/versions/{_segment(n)}',
            answer=VersionRow,
        )

    async def who_has_access(self, slug: Slug) -> DocumentAccessView:
        """Everyone with access to the document by name, group, role, field, rule or relation, and why."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/who-has-access',
            answer=DocumentAccessView,
        )

    async def withdraw(self, slug: Slug, n: int, body: DecisionReason) -> DocumentDecisions:
        """Withdraw your approval of one version; it is withdrawn when withdrawals meet the rule"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/versions/{_segment(n)}/withdraw',
            body=body,
            answer=DocumentDecisions,
        )


class GraphApi:
    """`graph`: The documents graph: Cypher, search, relations and paths."""

    def __init__(self, call: Callable[..., Any]) -> None:
        self._call = call

    async def carrying(self, project_id: Ref) -> CarryingView:
        """A project's carrying rules"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/carrying',
            answer=CarryingView,
        )

    async def cypher(self, body: GraphCypherQuery) -> CypherAnswer:
        """Run your own read-only Cypher over the documents you may open, in one project or all of them"""
        return await self._call(
            'POST',
            '/v1/docchain/graph/cypher',
            body=body,
            answer=CypherAnswer,
        )

    def cypher_stream(self, body: GraphCypherQuery) -> Lines:
        """Run your own read-only Cypher over the documents you may open, in one project or all of them"""
        return self._call(
            'POST',
            '/v1/docchain/graph/cypher',
            body=body,
            kind='lines',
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

    async def decide_relation(self, relation_id: Ref, body: RelationDecision) -> RelationRow:
        """By whoever may write its source document; outside the version's hash, as a derivation edge's judgement
        is.
        """
        return await self._call(
            'POST',
            f'/v1/docchain/relations/{_segment(id_of(relation_id, "relation_id"))}/decision',
            body=body,
            answer=RelationRow,
        )

    async def may(self, body: MayAsked) -> MayAnswer:
        """Of `documents` (slugs), the ones the caller may take `action` on: readable, and a rule of their type
        granting `action:<action>` names them, its condition holding now.
        """
        return await self._call(
            'POST',
            '/v1/docchain/may',
            body=body,
            answer=MayAnswer,
        )

    async def path(self, *, from_: str, to: str, type: list[str] | None = None) -> RelationEdges:
        """The chain of fewest relations between two documents (weighed routes: Cypher over RELATES)"""
        return await self._call(
            'GET',
            '/v1/docchain/relations/path',
            params={'from': from_, 'to': to, 'type': type},
            answer=RelationEdges,
        )

    async def project_links(self, project_id: Ref) -> ProjectLinks:
        """What each document's current version was built on: the project's graph without one read per document."""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/links',
            answer=ProjectLinks,
        )

    async def project_relations(self, project_id: Ref) -> ProjectRelations:
        """What each document's head declares, proposed ones included: the project's graph without one read per
        document.
        """
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/relations',
            answer=ProjectRelations,
        )

    async def queries(self, project_id: Ref) -> SavedQueries:
        """A project's saved queries"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/queries',
            answer=SavedQueries,
        )

    async def read_export(
        self,
        export_id: Ref,
        *,
        after: int = -1,
        limit: int = 1000,
        content: bool = False,
    ) -> ExportPage:
        """A page of your export: each document as its pinned version holds it"""
        return await self._call(
            'GET',
            f'/v1/docchain/exports/{_segment(id_of(export_id, "export_id"))}',
            params={'after': after, 'limit': limit, 'content': content},
            answer=ExportPage,
        )

    async def relations(
        self,
        slug: Slug,
        *,
        type: list[str] | None = None,
        depth: int = 1,
        direction: str = 'out',
        include_candidates: bool = False,
    ) -> RelationEdges:
        """A document's typed relations, walked by type and depth"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/relations',
            params={'type': type, 'depth': depth, 'direction': direction, 'include_candidates': include_candidates},
            answer=RelationEdges,
        )

    async def remove_query(self, project_id: Ref, name: str) -> None:
        """Remove a project's saved query"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/queries/{_segment(name)}',
            answer=None,
            kind='none',
        )

    async def run_queries(self, project_id: Ref, body: SavedQueryBatch) -> SavedQueryAnswers:
        """Each query as `run_query` would answer it, but what the caller may see is worked out once for all of
        them, in one transaction.
        """
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/queries/run-many',
            body=body,
            answer=SavedQueryAnswers,
        )

    async def run_query(self, project_id: Ref, name: str, body: RunSavedQuery) -> CypherAnswer:
        """Run a project's saved query over what you may open"""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/queries/{_segment(name)}/run',
            body=body,
            answer=CypherAnswer,
        )

    async def save_query(self, project_id: Ref, name: str, body: SavedQuery) -> SavedQueryView:
        """Read-only Cypher whose every `$parameter` is declared with a default; checked now, as it will run."""
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/queries/{_segment(name)}',
            body=body,
            answer=SavedQueryView,
        )

    async def search(self, *, q: str, project_id: Ref, limit: int = 10, meta: list[str] | None = None) -> SearchResults:
        """Find passages by meaning across the documents you can open."""
        return await self._call(
            'GET',
            '/v1/docchain/shared/search',
            params={'q': q, 'limit': limit, 'project_id': id_of(project_id, 'project_id'), 'meta': meta},
            answer=SearchResults,
        )

    async def set_carrying(self, project_id: Ref, body: Carrying) -> CarryingView:
        """By the project's creator or an organisation's admin: who, named in which fields of a type, reads or
        writes what reaches such a document along which relations, in at most how many hops.
        """
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/carrying',
            body=body,
            answer=CarryingView,
        )

    async def set_relation_types(self, project_id: Ref, body: RelationVocabulary) -> ProjectRow:
        """By the project's creator or an organisation's admin: the types bind everybody who files in it."""
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/relation-types',
            body=body,
            answer=ProjectRow,
        )

    async def similar(self, slug: Slug, *, limit: int = 10) -> SearchResults:
        """Documents closest in meaning to this one, among those you can open."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/similar',
            params={'limit': limit},
            answer=SearchResults,
        )

    async def start_export(self, body: ExportAsked) -> ExportStarted:
        """Decided once: what you may see now, each document at its head version now."""
        return await self._call(
            'POST',
            '/v1/docchain/exports',
            body=body,
            answer=ExportStarted,
        )


class SqlApi:
    """`sql`: Raw read-only SQL over the organisation's tables, as only what the caller may read."""

    def __init__(self, call: Callable[..., Any]) -> None:
        self._call = call

    def query(self, body: SqlQuery) -> Lines:
        """Run your own read-only SQL over the documents you may open, answered as it streams"""
        return self._call(
            'POST',
            '/v1/docchain/sql',
            body=body,
            kind='lines',
        )

    async def query_many(self, body: SqlBatch) -> SqlAnswers:
        """What a page asks: each statement as `sql_query` would answer it, whole, but read in one transaction
        with one connection and one lease.
        """
        return await self._call(
            'POST',
            '/v1/docchain/sql/many',
            body=body,
            answer=SqlAnswers,
        )


class WatchesApi:
    """`watches`: Watches: conditions over documents, and the events that tell whom they name."""

    def __init__(self, call: Callable[..., Any]) -> None:
        self._call = call

    async def create(self, body: NewWatch) -> WatchView:
        """It fires from now on: the documents that already meet it are recorded, not announced."""
        return await self._call(
            'POST',
            '/v1/docchain/watches',
            body=body,
            answer=WatchView,
        )

    async def delete(self, watch_id: Ref) -> None:
        """Remove a watch"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}',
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

    async def get(self, watch_id: Ref) -> WatchView:
        """One of your watches"""
        return await self._call(
            'GET',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}',
            answer=WatchView,
        )

    async def list(self) -> WatchesView:
        """Your watches"""
        return await self._call(
            'GET',
            '/v1/docchain/watches',
            answer=WatchesView,
        )

    async def pause(self, watch_id: Ref) -> WatchView:
        """Stop a watch firing"""
        return await self._call(
            'POST',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}/pause',
            answer=WatchView,
        )

    async def recipients(self, watch_id: Ref, seq: int, *, after: str = '', limit: int = 1000) -> Recipients:
        """For an event whose webhook said `recipients_more`: the people it tells now, in user id order."""
        return await self._call(
            'GET',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}/events/{_segment(seq)}/recipients',
            params={'after': after, 'limit': limit},
            answer=Recipients,
        )

    async def remove_webhook(self, watch_id: Ref) -> None:
        """Stop sending a watch's events to a URL"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}/webhook',
            answer=None,
            kind='none',
        )

    async def resume(self, watch_id: Ref) -> WatchView:
        """It fires from now on: what changed while it was paused is recorded, not announced."""
        return await self._call(
            'POST',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}/resume',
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

    async def set_webhook(self, watch_id: Ref, body: WebhookSet) -> WebhookSecret:
        """Signed batches of its events, sent after the writes that made them, retried until taken."""
        return await self._call(
            'PUT',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}/webhook',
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

    async def update(self, watch_id: Ref, body: WatchChange) -> WatchView:
        """A changed condition fires from now on, as a new watch does: what meets it is recorded, not announced."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/watches/{_segment(id_of(watch_id, "watch_id"))}',
            body=body,
            answer=WatchView,
        )


class FilesApi:
    """`files`: A document's files, and the organisation's own store they are kept in."""

    def __init__(self, call: Callable[..., Any]) -> None:
        self._call = call

    async def announce(self, slug: Slug, body: NewFile) -> FileRow:
        """For whoever may write the document."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/files',
            body=body,
            answer=FileRow,
        )

    async def connect_store(self, body: NewFileStore) -> FileStoreStatus:
        """Tried with a small file first: a store that does not take, give back and delete it is not kept."""
        return await self._call(
            'PUT',
            '/v1/docchain/file-store',
            body=body,
            answer=FileStoreStatus,
        )

    async def disconnect_store(self) -> None:
        """Disconnect the store, as an organisation admin; refused while it holds files"""
        return await self._call(
            'DELETE',
            '/v1/docchain/file-store',
            answer=None,
            kind='none',
        )

    async def known(self, *, added_by: str = '', about: str = '', after: str = '', limit: int = 100) -> KnownFiles:
        """The organisation's files, for its admin: whoever added them, or whomever they are about"""
        return await self._call(
            'GET',
            '/v1/docchain/file-store/files',
            params={'added_by': added_by, 'about': about, 'after': after, 'limit': limit},
            answer=KnownFiles,
        )

    async def link(self, slug: Slug, file_id: Ref) -> FileLink:
        """For whoever may read the document."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/files/{_segment(id_of(file_id, "file_id"))}/link',
            answer=FileLink,
        )

    async def list(self, slug: Slug) -> FileList:
        """A document's files: its current version's, and those of earlier ones"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/files',
            answer=FileList,
        )

    async def remove(self, slug: Slug, file_id: Ref) -> None:
        """Remove a file's content for good, as an organisation admin; the versions that carry it stay"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/files/{_segment(id_of(file_id, "file_id"))}',
            answer=None,
            kind='none',
        )

    async def store(self) -> FileStoreStatus:
        """Whether files can be added; for an organisation admin, where they go"""
        return await self._call(
            'GET',
            '/v1/docchain/file-store',
            answer=FileStoreStatus,
        )


class BiApi:
    """`bi`: The BI export: how current it is, and what it holds (an admin's)."""

    def __init__(self, call: Callable[..., Any]) -> None:
        self._call = call

    async def apps(self) -> BiAppGrants:
        """The apps that may manage BI logins"""
        return await self._call(
            'GET',
            '/v1/docchain/bi/apps',
            answer=BiAppGrants,
        )

    async def change_login(self, name: str, body: BiLoginChange) -> BiLoginView:
        """A BI login's connection limit and statement timeout"""
        return await self._call(
            'PATCH',
            f'/v1/docchain/bi/logins/{_segment(name)}',
            body=body,
            answer=BiLoginView,
        )

    async def config(self) -> BiConfigView:
        """The BI export's configuration"""
        return await self._call(
            'GET',
            '/v1/docchain/bi/config',
            answer=BiConfigView,
        )

    async def create_login(self, body: BiLoginCreate) -> BiLoginView:
        """Make a BI login: what it may read and its load limits; its password shown this once"""
        return await self._call(
            'POST',
            '/v1/docchain/bi/logins',
            body=body,
            answer=BiLoginView,
        )

    async def delete_view(self, name: str) -> None:
        """Delete a BI view"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/bi/views/{_segment(name)}',
            answer=None,
            kind='none',
        )

    async def disable(self) -> BiStatus:
        """Switch off the BI export for this organisation"""
        return await self._call(
            'POST',
            '/v1/docchain/bi/disable',
            answer=BiStatus,
        )

    async def disable_login(self, name: str) -> BiLoginView:
        """Disable a BI login: its open sessions end, no other login is touched"""
        return await self._call(
            'POST',
            f'/v1/docchain/bi/logins/{_segment(name)}/disable',
            answer=BiLoginView,
        )

    async def enable(self) -> BiLogin:
        """Switch on the BI export for this organisation: its login, with the password shown this once"""
        return await self._call(
            'POST',
            '/v1/docchain/bi/enable',
            answer=BiLogin,
        )

    async def enable_login(self, name: str) -> BiLoginView:
        """Enable a disabled BI login again, with its password as it was"""
        return await self._call(
            'POST',
            f'/v1/docchain/bi/logins/{_segment(name)}/enable',
            answer=BiLoginView,
        )

    async def grant_app(self, app_id: Ref) -> BiAppGrants:
        """Let an app manage BI logins: those it makes, in this organisation"""
        return await self._call(
            'PUT',
            f'/v1/docchain/bi/apps/{_segment(id_of(app_id, "app_id"))}',
            answer=BiAppGrants,
        )

    async def login(self, name: str) -> BiLoginView:
        """One BI login"""
        return await self._call(
            'GET',
            f'/v1/docchain/bi/logins/{_segment(name)}',
            answer=BiLoginView,
        )

    async def login_history(self) -> BiLoginHistory:
        """Every change to the organisation's BI logins and the apps that manage them, newest first"""
        return await self._call(
            'GET',
            '/v1/docchain/bi/history',
            answer=BiLoginHistory,
        )

    async def logins(self) -> BiLoginList:
        """An org admin's: every one."""
        return await self._call(
            'GET',
            '/v1/docchain/bi/logins',
            answer=BiLoginList,
        )

    async def new_password(self) -> BiLogin:
        """A new password for the BI export's login, shown this once; the old one stops working"""
        return await self._call(
            'POST',
            '/v1/docchain/bi/password',
            answer=BiLogin,
        )

    async def put_view(self, name: str, body: BiViewChange) -> BiView:
        """Checked by making it over the bi tables as they stand (422 when it does not work or reads outside bi,
        409 while the export is off or not built yet); in bi within moments, and made again at every build.
        """
        return await self._call(
            'PUT',
            f'/v1/docchain/bi/views/{_segment(name)}',
            body=body,
            answer=BiView,
        )

    async def remove_login(self, name: str) -> None:
        """Remove a BI login: its open sessions end and its role is dropped"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/bi/logins/{_segment(name)}',
            answer=None,
            kind='none',
        )

    async def revoke_app(self, app_id: Ref) -> BiAppGrants:
        """Stop an app managing BI logins; the logins it made stay, for an org admin to manage"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/bi/apps/{_segment(id_of(app_id, "app_id"))}',
            answer=BiAppGrants,
        )

    async def set_config(self, body: BiConfigChange) -> BiConfigView:
        """Fields left out, relation columns, pinned column names; the tables are made again within moments."""
        return await self._call(
            'PUT',
            '/v1/docchain/bi/config',
            body=body,
            answer=BiConfigView,
        )

    async def set_login_limits(self, name: str, body: BiLimitsInput) -> BiLoginView:
        """What a BI login may read: the types listed, and per type the field values; at its next query"""
        return await self._call(
            'PUT',
            f'/v1/docchain/bi/logins/{_segment(name)}/limits',
            body=body,
            answer=BiLoginView,
        )

    async def status(self) -> BiStatus:
        """The BI export: on, where, how current"""
        return await self._call(
            'GET',
            '/v1/docchain/bi',
            answer=BiStatus,
        )

    async def views(self) -> list[BiView]:
        """The organisation's BI views"""
        return await self._call(
            'GET',
            '/v1/docchain/bi/views',
            answer=list[BiView],
        )


class StorageApi:
    """`storage`: An organisation's graph and its replicas (an igni super admin's)."""

    def __init__(self, call: Callable[..., Any]) -> None:
        self._call = call

    async def add_replica(self, org_id: Ref, body: NewReplica) -> StorageReplicas:
        """Add a replica: filled from Postgres while the others serve, then read like them"""
        return await self._call(
            'POST',
            f'/v1/docchain/storage/{_segment(id_of(org_id, "org_id"))}/replicas',
            body=body,
            answer=StorageReplicas,
        )

    async def organisation(self, org_id: Ref) -> OrganisationStorage:
        """An organisation's graph, if it has one"""
        return await self._call(
            'GET',
            f'/v1/docchain/storage/{_segment(id_of(org_id, "org_id"))}',
            answer=OrganisationStorage,
        )

    async def remove(self, org_id: Ref) -> None:
        """Forget an organisation's graph, switching DocChain off for it; the graph itself is untouched"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/storage/{_segment(id_of(org_id, "org_id"))}',
            answer=None,
            kind='none',
        )

    async def remove_replica(self, org_id: Ref, replica_id: Ref) -> StorageReplicas:
        """Stop using a replica; its graph is left as it is"""
        return await self._call(
            'DELETE',
            (
                f'/v1/docchain/storage/{_segment(id_of(org_id, "org_id"))}/replicas'
                f'/{_segment(id_of(replica_id, "replica_id"))}'
            ),
            answer=StorageReplicas,
        )

    async def replicas(self, org_id: Ref) -> StorageReplicas:
        """An organisation's graph replicas and their states"""
        return await self._call(
            'GET',
            f'/v1/docchain/storage/{_segment(id_of(org_id, "org_id"))}/replicas',
            answer=StorageReplicas,
        )

    async def set(self, org_id: Ref, body: GraphConnection) -> OrganisationStorage:
        """Connects and checks it is Neo4j 5 or later first: a graph that does not answer is never kept."""
        return await self._call(
            'PUT',
            f'/v1/docchain/storage/{_segment(id_of(org_id, "org_id"))}',
            body=body,
            answer=OrganisationStorage,
        )


class DocChainApi:
    """Every operation of the client API; the client provides `_call`."""

    chain: ChainApi
    graph: GraphApi
    sql: SqlApi
    watches: WatchesApi
    files: FilesApi
    bi: BiApi
    storage: StorageApi

    def _call(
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

    async def accept_library(self, library_id: Ref) -> OfferedLibrary:
        """A read-only project of your organisation's, holding a copy of each release from now on."""
        return await self._call(
            'POST',
            f'/v1/docchain/libraries/{_segment(id_of(library_id, "library_id"))}/accept',
            answer=OfferedLibrary,
        )

    async def add_group_member(self, group_id: Ref, body: AddMember) -> Group:
        """Add Group Member"""
        return await self._call(
            'POST',
            f'/v1/docchain/groups/{_segment(id_of(group_id, "group_id"))}/members',
            body=body,
            answer=Group,
        )

    async def ask_for_access(self, slug: Slug, body: AskForAccess) -> LockedDocument:
        """Ask to be let into a document — for yourself or a colleague."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/access',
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

    async def bulk_access(self, body: BulkAccess, *, keep_going: bool = False, dry_run: bool = False) -> BulkAccessDone:
        """Up to 1,000 documents, as one change."""
        return await self._call(
            'PUT',
            '/v1/docchain/bulk/access',
            params={'keep_going': keep_going, 'dry_run': dry_run},
            body=body,
            answer=BulkAccessDone,
        )

    async def bulk_delete(self, body: BulkDelete, *, keep_going: bool = False, dry_run: bool = False) -> BulkDeleted:
        """Up to 1,000 of the caller's documents, as one change."""
        return await self._call(
            'POST',
            '/v1/docchain/bulk/delete',
            params={'keep_going': keep_going, 'dry_run': dry_run},
            body=body,
            answer=BulkDeleted,
        )

    async def bulk_documents(
        self,
        project_id: Ref,
        body: BulkDocuments,
        *,
        keep_going: bool = False,
        dry_run: bool = False,
    ) -> BulkDocumentsDone:
        """Up to 1,000 documents into one project, as one change."""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/bulk/documents',
            params={'keep_going': keep_going, 'dry_run': dry_run},
            body=body,
            answer=BulkDocumentsDone,
        )

    async def bulk_moves(self, body: BulkMoves, *, keep_going: bool = False, dry_run: bool = False) -> BulkMovesDone:
        """Up to 1,000 documents, as one change: each moved as a single move would be, by whoever its transition
        names, recorded in its ledger.
        """
        return await self._call(
            'POST',
            '/v1/docchain/bulk/moves',
            params={'keep_going': keep_going, 'dry_run': dry_run},
            body=body,
            answer=BulkMovesDone,
        )

    async def bulk_versions(
        self,
        body: BulkVersions,
        *,
        keep_going: bool = False,
        dry_run: bool = False,
    ) -> BulkVersionsDone:
        """Up to 1,000 versions, as one change: each as a single write would be, against its own `base_n`."""
        return await self._call(
            'POST',
            '/v1/docchain/bulk/versions',
            params={'keep_going': keep_going, 'dry_run': dry_run},
            body=body,
            answer=BulkVersionsDone,
        )

    async def change_type(self, type_id: Ref, body: ChangeType) -> DocumentType:
        """Add, rename, change or remove fields."""
        return await self._call(
            'PUT',
            f'/v1/docchain/types/{_segment(id_of(type_id, "type_id"))}',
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

    async def create_folder(self, body: CreateFolder, *, project_id: Ref = '') -> FolderRow:
        """Make a folder, at top level or inside a folder or document."""
        return await self._call(
            'POST',
            '/v1/docchain/shared/folders',
            params={'project_id': id_of(project_id, 'project_id')},
            body=body,
            answer=FolderRow,
        )

    async def create_group(self, project_id: Ref, body: GroupName) -> Group:
        """Create Group"""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/groups',
            body=body,
            answer=Group,
        )

    async def create_org_group(self, body: GroupName) -> Group:
        """A group of the whole organisation (a role, say): an organisation admin's to make and manage."""
        return await self._call(
            'POST',
            '/v1/docchain/groups',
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

    async def create_type(self, project_id: Ref, body: TypeDefinitionInput) -> DocumentType:
        """Create Type"""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/types',
            body=body,
            answer=DocumentType,
        )

    async def decisions_due(
        self,
        *,
        before: datetime | None = None,
        project_id: Ref = '',
        approver: str = '',
    ) -> DueDecisions:
        """What awaits a decision, and approvals that expire, across the documents you may open"""
        return await self._call(
            'GET',
            '/v1/docchain/decisions/due',
            params={'before': before, 'project_id': id_of(project_id, 'project_id'), 'approver': approver},
            answer=DueDecisions,
        )

    async def define_type(self, project_id: Ref, name: str, body: TypeDefinitionInput) -> DefinedType:
        """Safe to send every time (from code that defines its types, say)."""
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/types/{_segment(name)}',
            body=body,
            answer=DefinedType,
        )

    async def delete_folder(self, folder_id: Ref) -> None:
        """Remove a folder."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/shared/folders/{_segment(id_of(folder_id, "folder_id"))}',
            answer=None,
            kind='none',
        )

    async def delete_group(self, group_id: Ref) -> None:
        """Refused while a document of the project or one of its types still names it."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/groups/{_segment(id_of(group_id, "group_id"))}',
            answer=None,
            kind='none',
        )

    async def delete_type(self, type_id: Ref) -> None:
        """Delete Type"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/types/{_segment(id_of(type_id, "type_id"))}',
            answer=None,
            kind='none',
        )

    async def document_roster(self, slug: Slug) -> DocumentRoster:
        """Who this document is shared with."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/people',
            answer=DocumentRoster,
        )

    async def erase_removed_documents(self, body: ResolveDocuments) -> ErasedDocuments:
        """Their ids resolve as unknown from then on."""
        return await self._call(
            'POST',
            '/v1/docchain/documents/erase',
            body=body,
            answer=ErasedDocuments,
        )

    async def field_library(self, project_id: Ref) -> FieldLibrary:
        """Fields defined once for the project, each with the types using it."""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/fields',
            answer=FieldLibrary,
        )

    async def find_projects(self, *, q: str = '', limit: int = 50) -> ProjectList:
        """The organisation's projects, by name"""
        return await self._call(
            'GET',
            '/v1/docchain/projects',
            params={'q': q, 'limit': limit},
            answer=ProjectList,
        )

    async def grant_view(self, slug: Slug, body: GrantView) -> None:
        """Let one more person read this document."""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/audience',
            body=body,
            answer=None,
            kind='none',
        )

    async def group_history(self, group_id: Ref) -> GroupHistory:
        """Group History"""
        return await self._call(
            'GET',
            f'/v1/docchain/groups/{_segment(id_of(group_id, "group_id"))}/history',
            answer=GroupHistory,
        )

    async def libraries(self) -> Libraries:
        """The libraries it publishes, and those offered to it."""
        return await self._call(
            'GET',
            '/v1/docchain/libraries',
            answer=Libraries,
        )

    async def list_comments(self, slug: Slug, *, include_resolved: bool = True) -> CommentList:
        """Read the comments on a shared document"""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/comments',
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

    async def list_groups(self, project_id: Ref) -> GroupList:
        """List Groups"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/groups',
            answer=GroupList,
        )

    async def list_org_groups(self) -> GroupList:
        """The organisation's own groups, named in any of its projects."""
        return await self._call(
            'GET',
            '/v1/docchain/groups',
            answer=GroupList,
        )

    async def list_types(self, project_id: Ref) -> TypeList:
        """List Types"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/types',
            answer=TypeList,
        )

    async def lock_project(self, project_id: Ref) -> ProjectRow:
        """An app that may define the project's types keeps it: from then on only that app changes its types,
        their access rules, its relation types, metadata keys and carrying rules; an organisation admin no
        longer does.
        """
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/lock',
            answer=ProjectRow,
        )

    async def locked_document(self, slug: Slug) -> LockedDocument:
        """What a document is, for somebody who cannot read it."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/access',
            answer=LockedDocument,
        )

    async def mention_options(self, slug: Slug, *, q: str = '') -> MentionOptions:
        """People a comment on this document could name."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/mentions',
            params={'q': q},
            answer=MentionOptions,
        )

    async def offer_library(self, library_id: Ref, org_id: Ref) -> None:
        """Offer a library to another organisation"""
        return await self._call(
            'PUT',
            (
                f'/v1/docchain/libraries/{_segment(id_of(library_id, "library_id"))}/offers'
                f'/{_segment(id_of(org_id, "org_id"))}'
            ),
            answer=None,
            kind='none',
        )

    async def organisation_apps(self) -> OrganisationApps:
        """The organisation's apps a document could be shared with."""
        return await self._call(
            'GET',
            '/v1/apps',
            answer=OrganisationApps,
        )

    async def place_document(self, slug: Slug, body: PlaceDocument) -> None:
        """File a document under a folder or another document, or put it away."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/place',
            body=body,
            answer=None,
            kind='none',
        )

    async def post_comment(self, slug: Slug, body: PostComment) -> CommentRow:
        """Comment on a version of a shared document"""
        return await self._call(
            'POST',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/comments',
            body=body,
            answer=CommentRow,
        )

    async def project_documents(
        self,
        project_id: Ref,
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
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/documents',
            params={'name': name, 'ref': ref, 'meta': meta, 'limit': limit, 'after': after},
            answer=ProjectDocuments,
        )

    async def project_status(self, project_id: Ref) -> ProjectStatus:
        """A project's header"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/status',
            answer=ProjectStatus,
        )

    async def publish_library(self, project_id: Ref, body: NewLibrary) -> LibraryView:
        """Make a project a library others may be offered"""
        return await self._call(
            'POST',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/library',
            body=body,
            answer=LibraryView,
        )

    async def read_group(self, group_id: Ref) -> Group:
        """Read Group"""
        return await self._call(
            'GET',
            f'/v1/docchain/groups/{_segment(id_of(group_id, "group_id"))}',
            answer=Group,
        )

    async def read_project(self, project_id: Ref) -> ProjectRow:
        """One project"""
        return await self._call(
            'GET',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}',
            answer=ProjectRow,
        )

    async def read_type(self, type_id: Ref) -> DocumentType:
        """Read Type"""
        return await self._call(
            'GET',
            f'/v1/docchain/types/{_segment(id_of(type_id, "type_id"))}',
            answer=DocumentType,
        )

    async def release_library(self, library_id: Ref, body: NewRelease) -> ReleaseView:
        """Every document of its project at its head version; copied into each organisation that accepted it."""
        return await self._call(
            'POST',
            f'/v1/docchain/libraries/{_segment(id_of(library_id, "library_id"))}/releases',
            body=body,
            answer=ReleaseView,
        )

    async def remove_group_member(self, group_id: Ref, member: Subject) -> Group:
        """They lose what the group gave them at once: groups are read on every request."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/groups/{_segment(id_of(group_id, "group_id"))}/members/{_segment(subject_of(member))}',
            answer=Group,
        )

    async def remove_library_field(self, project_id: Ref, name: str) -> None:
        """Remove a field from the project's library, once no type uses it"""
        return await self._call(
            'DELETE',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/fields/{_segment(name)}',
            answer=None,
            kind='none',
        )

    async def rename_group(self, group_id: Ref, body: GroupName) -> Group:
        """Rename Group"""
        return await self._call(
            'PUT',
            f'/v1/docchain/groups/{_segment(id_of(group_id, "group_id"))}',
            body=body,
            answer=Group,
        )

    async def reply_to_comment(self, comment_id: Ref, body: PostReply) -> CommentRow:
        """Keyed on the comment, not on the document's slug."""
        return await self._call(
            'POST',
            f'/v1/docchain/comments/{_segment(id_of(comment_id, "comment_id"))}/replies',
            body=body,
            answer=CommentRow,
        )

    async def resolve_comment(self, comment_id: Ref, body: ResolveComment) -> CommentRow:
        """Owner only — adjudicating a comment is the owner's call."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/comments/{_segment(id_of(comment_id, "comment_id"))}',
            body=body,
            answer=CommentRow,
        )

    async def resolve_documents(self, body: ResolveDocuments) -> ResolvedDocuments:
        """A deleted document tells only that it was, when, and its last version's hash: never its title or text."""
        return await self._call(
            'POST',
            '/v1/docchain/documents/resolve',
            body=body,
            answer=ResolvedDocuments,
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

    async def save_library_field(self, project_id: Ref, name: str, body: LibraryFieldChange) -> LibraryField:
        """Refused as a whole, naming the documents, when a type using it has documents whose values it would not
        keep.
        """
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/fields/{_segment(name)}',
            body=body,
            answer=LibraryField,
        )

    async def set_metadata_schema(self, project_id: Ref, body: MetadataSchema) -> ProjectRow:
        """By the project's creator or an organisation's admin: the keys bind everybody who files in it."""
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/metadata-schema',
            body=body,
            answer=ProjectRow,
        )

    async def set_saved_query_savers(self, project_id: Ref, body: SavedQuerySavers) -> ProjectRow:
        """By the project's creator or an organisation's admin: who else may save queries; empty = only them."""
        return await self._call(
            'PUT',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/saved-query-savers',
            body=body,
            answer=ProjectRow,
        )

    async def settle_ask(self, slug: Slug, request_id: Ref, body: SettleAsk) -> None:
        """Let them in, or do not."""
        return await self._call(
            'POST',
            (
                f'/v1/docchain/shared/{_segment(slug_of(slug))}/access-requests'
                f'/{_segment(id_of(request_id, "request_id"))}'
            ),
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

    async def tree(self, *, include_archived: bool = False, project_id: Ref = '') -> DocumentTree:
        """The folders and documents you have, as one tree."""
        return await self._call(
            'GET',
            '/v1/docchain/shared/tree',
            params={'include_archived': include_archived, 'project_id': id_of(project_id, 'project_id')},
            answer=DocumentTree,
        )

    async def type_history(self, type_id: Ref) -> TypeHistory:
        """Type History"""
        return await self._call(
            'GET',
            f'/v1/docchain/types/{_segment(id_of(type_id, "type_id"))}/history',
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

    async def unlock_project(self, project_id: Ref) -> ProjectRow:
        """Only the app keeping it lets it go; then its creator and organisation admins change it as before."""
        return await self._call(
            'DELETE',
            f'/v1/docchain/projects/{_segment(id_of(project_id, "project_id"))}/lock',
            answer=ProjectRow,
        )

    async def update_folder(self, folder_id: Ref, body: UpdateFolder) -> FolderRow:
        """Rename, move or archive a folder."""
        return await self._call(
            'PATCH',
            f'/v1/docchain/shared/folders/{_segment(id_of(folder_id, "folder_id"))}',
            body=body,
            answer=FolderRow,
        )

    async def waiting_on(self, slug: Slug) -> AccessAsks:
        """Who is waiting to be let into this document."""
        return await self._call(
            'GET',
            f'/v1/docchain/shared/{_segment(slug_of(slug))}/access-requests',
            answer=AccessAsks,
        )

    async def withdraw_library(self, library_id: Ref, org_id: Ref) -> None:
        """Stop offering a library to an organisation; what it holds stays"""
        return await self._call(
            'DELETE',
            (
                f'/v1/docchain/libraries/{_segment(id_of(library_id, "library_id"))}/offers'
                f'/{_segment(id_of(org_id, "org_id"))}'
            ),
            answer=None,
            kind='none',
        )
