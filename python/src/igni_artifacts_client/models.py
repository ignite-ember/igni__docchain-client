"""Every shape the client API sends or answers, as a Pydantic model.

GENERATED from openapi.json by tools/codegen.py; do not edit.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class AccessAsk(BaseModel):
    """One request, as the owner sees it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    identity: str
    name: str = Field(default='')
    asked_by_name: str = Field(default='')
    note: str = Field(default='')
    status: str = Field(default='pending')
    created_at: datetime


class AccessAsks(BaseModel):
    """The queue waiting on one document."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    asks: list[AccessAsk] = Field(default_factory=list)


class AncestorBreak(BaseModel):
    """A version whose own link holds, written from a version of another document that does not."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    kind: str
    detail: str
    ancestor_id: str = Field(default='')
    ancestor_slug: str = Field(default='')
    ancestor_title: str = Field(default='')
    ancestor_n: int = Field(default=0)
    ancestor_visible: bool = Field(default=True)
    root_id: str = Field(default='')
    root_slug: str = Field(default='')
    root_title: str = Field(default='')
    root_n: int = Field(default=0)
    root_kind: str = Field(default='')
    root_visible: bool = Field(default=True)


class AppendAccepted(BaseModel):
    """AppendAccepted"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    head_n: int


class AppendVersion(BaseModel):
    """One append to a co-authored chain."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    content: str
    base_n: int
    sources: dict[str, Any] = Field(default_factory=dict)
    html: str | None = Field(default=None)
    metadata: dict[str, Any] | None = Field(default=None)
    relations: list[RelationDeclaration] | None = Field(default=None)
    citations: list[CitedSource] = Field(default_factory=list)
    session_id: str | None = Field(default=None)


class AskForAccess(BaseModel):
    """A request to be let in — for yourself, or for a colleague."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str = Field(default='')
    note: str = Field(default='')


class BindFolder(BaseModel):
    """Join this folder to a project: after a choice, a search, or `/docchain project use <name>`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    machine_id: str
    path: str
    remote: str | None = Field(default=None)
    project_id: str


class ChainBreak(BaseModel):
    """The first place a chain does not hold, and what is wrong there."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    kind: str
    detail: str


class ChainReport(BaseModel):
    """One document's chain, walked."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    doc_id: str
    slug: str = Field(default='')
    ok: bool
    versions: int
    head_n: int = Field(default=0)
    head_hash: str = Field(default='')
    broken: ChainBreak | None = Field(default=None)
    ancestry: AncestorBreak | None = Field(default=None)
    unverified: list[UnverifiedAncestor] = Field(default_factory=list)


class CitedPassage(BaseModel):
    """One paragraph a write says it drew on."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    chunk_id: str
    quote: str = Field(default='')
    used_in: list[MyParagraph] = Field(default_factory=list)


class CitedSource(BaseModel):
    """Something outside the product that this version quoted."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    url: str
    kind: str = Field(default='')
    title: str = Field(default='')
    fetched_at: str = Field(default='')


class Colleague(BaseModel):
    """One person from the directory, with no document in the question."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    user_id: str
    email: str
    name: str


class Colleagues(BaseModel):
    """Who this account could share something with."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    people: list[Colleague] = Field(default_factory=list)


class CommentList(BaseModel):
    """CommentList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    comments: list[CommentRow] = Field(default_factory=list)
    cursor: datetime | None = Field(default=None)


class CommentRow(BaseModel):
    """CommentRow"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    doc_id: str
    version: int
    thread_id: str
    parent_id: str | None = Field(default=None)
    quote: str = Field(default='')
    quote_start: int | None = Field(default=None)
    quote_end: int | None = Field(default=None)
    body: str
    suggested_text: str | None = Field(default=None)
    status: str
    resolved_in_n: int | None = Field(default=None)
    author_email: str | None = Field(default=None)
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)


class CreateFolder(BaseModel):
    """A folder to make, and optionally the id it already has."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    parent_id: str | None = Field(default=None)
    folder_id: str = Field(default='')


class CreateProject(BaseModel):
    """A name somebody typed."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str


class CypherAnswer(BaseModel):
    """What a query returned, or why it did not run."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    columns: list[str] = Field(default_factory=list)
    rows: list[dict[str, Any]] = Field(default_factory=list)
    truncated: bool = Field(default=False)
    error: str = Field(default='')


class DecideEdge(BaseModel):
    """DecideEdge"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    state: str


class DocumentPerson(BaseModel):
    """One named person on a document, and what they may do."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str
    user_id: str = Field(default='')
    email: str = Field(default='')
    name: str = Field(default='')
    role: str = Field(default='reader')
    is_app: bool = Field(default=False)


class DocumentRoster(BaseModel):
    """Everyone who can open a document, as far as it can be said."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    people: list[DocumentPerson] = Field(default_factory=list)
    reach: str = Field(default='private')
    domain: str = Field(default='')
    can_manage: bool = Field(default=False)
    url: str = Field(default='')


class DocumentTree(BaseModel):
    """The folders and the documents in one answer."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    folders: list[FolderRow] = Field(default_factory=list)
    documents: list[SharedDocumentSummary] = Field(default_factory=list)


class DraftFrame(BaseModel):
    """The live draft, sent once on joining."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: Literal['draft'] = Field(default='draft')
    updates: list[str] = Field(default=[])
    base_n: int = Field(default=0)
    crowded: bool = Field(default=False)


class DraftPublished(BaseModel):
    """The version a draft became."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int = Field(default=0)


class DraftState(BaseModel):
    """The edit in progress, as anybody who may read it sees it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    exists: bool = Field(default=False)
    content: str = Field(default='')
    base_n: int = Field(default=0)
    head_n: int = Field(default=0)
    updated_by: str = Field(default='')


class EdgeEvidence(BaseModel):
    """Why an edge is believed, which is not the same as who said so."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    edge_id: str
    source_slug: str
    source_title: str
    pinned_n: int
    asserted_by: str | None = Field(default=None)
    passages: list[CitedPassage] = Field(default_factory=list)


class EdgeReview(BaseModel):
    """An advisory verdict on a proposed source, and the two versions it was formed on."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    verdict: str
    reason: str = Field(default='')
    dependent_n: int
    source_n: int


class Folder(BaseModel):
    """One folder on one machine, as igni names it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    machine_id: str
    path: str
    remote: str | None = Field(default=None)


class FolderProject(BaseModel):
    """Which project the folder is: `bound`, `joined`, `choose` (see `candidates`) or `unbound`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    status: str
    project: ProjectRow | None = Field(default=None)
    candidates: list[ProjectRow] = Field(default_factory=list)


class FolderRow(BaseModel):
    """One folder in somebody's filing."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    parent_id: str | None = Field(default=None)
    archived: bool = Field(default=False)
    updated_at: datetime | None = Field(default=None)


class GrantView(BaseModel):
    """Let one more person read this document."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str


class GraphCypherQuery(BaseModel):
    """A read-only query, its parameters, and where it reads."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    cypher: str
    parameters: dict[str, Any] = Field(default_factory=dict)
    project_id: str | None = Field(default=None)
    semantic_query: str = Field(default='')
    max_rows: int = Field(default=1000)


class HTTPValidationError(BaseModel):
    """HTTPValidationError"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    detail: list[ValidationError] = Field(default_factory=list)


class HelloFrame(BaseModel):
    """First frame out, so a client knows which occupant is itself."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: Literal['hello'] = Field(default='hello')
    you: OccupantView
    heartbeat: int


class HoldEvent(BaseModel):
    """One hold placed or released."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    action: str
    by_user_id: str
    by_email: str | None = Field(default=None)
    holder_user_id: str
    note: str = Field(default='')
    at: datetime


class HoldHistory(BaseModel):
    """HoldHistory"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    events: list[HoldEvent] = Field(default_factory=list)


class HoldReleased(BaseModel):
    """HoldReleased"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    released: bool
    hold: HoldView | None = Field(default=None)


class HoldView(BaseModel):
    """A "still editing" hold, as the documents waiting on it show it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document: Named
    held_by_user_id: str
    held_by: str
    note: str = Field(default='')
    held_at: datetime
    long_held: bool = Field(default=False)


class Lineage(BaseModel):
    """What a version was built on, and what was built on it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    sources: list[LineageEdge] = Field(default_factory=list)
    dependents: list[LineageEdge] = Field(default_factory=list)
    citations: list[CitedSource] = Field(default_factory=list)
    hidden: int = Field(default=0)


class LineageEdge(BaseModel):
    """One derivation, with the end the reader did not ask about named."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    dependent_slug: str
    dependent_doc_id: str = Field(default='')
    dependent_title: str
    dependent_n: int
    source_slug: str
    source_doc_id: str = Field(default='')
    source_title: str
    pinned_n: int
    source_head_n: int
    state: str
    is_stale: bool
    asserted_by: str | None = Field(default=None)
    cited_passages: int = Field(default=0)


class LockedDocument(BaseModel):
    """What somebody who cannot read a document is told about it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    open: bool = Field(default=False)
    title: str = Field(default='')
    owner_name: str = Field(default='')
    owner_email: str = Field(default='')
    asked: bool = Field(default=False)
    declined: bool = Field(default=False)


class MentionCandidate(BaseModel):
    """One person a comment could name, and whether they could read it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    user_id: str
    email: str
    name: str
    has_access: bool
    pending: bool = Field(default=False)


class MentionOptions(BaseModel):
    """Who can be named here, and what to do about the ones who cannot."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    people: list[MentionCandidate] = Field(default_factory=list)
    can_grant: bool = Field(default=False)
    owner_name: str | None = Field(default=None)
    owner_email: str | None = Field(default=None)


class MetadataSchema(BaseModel):
    """The metadata keys a project's documents carry, and each one's type: text, number, date, boolean or list."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    keys: dict[str, str] = Field(default_factory=dict)


class MovedSource(BaseModel):
    """One source of a document that has moved past the version it was built on."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    edge_id: str
    source: Named
    pinned_n: int
    head_n: int
    behind: int
    hold: HoldView | None = Field(default=None)


class MyParagraph(BaseModel):
    """A paragraph of *this* document that drew on a cited passage."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    chunk_id: str
    text: str
    line_from: int
    line_to: int


class Named(BaseModel):
    """A document as a reader is shown it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str = Field(default='')
    doc_id: str = Field(default='')
    title: str = Field(default='')
    visible: bool = Field(default=True)


class OccupantView(BaseModel):
    """One person in a document, as every other person sees them."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    user_id: str = Field(default='')
    name: str = Field(default='')
    email: str = Field(default='')
    session_id: str = Field(default='')
    colour: str = Field(default='')
    editing: bool = Field(default=False)


class OrganisationApp(BaseModel):
    """One of the organisation's apps, as a document can name it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str
    app_id: str
    name: str


class OrganisationApps(BaseModel):
    """The organisation's apps a document could be shared with."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    apps: list[OrganisationApp] = Field(default_factory=list)


class OwnerTransferred(BaseModel):
    """OwnerTransferred"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    owner_user_id: str
    org_id: str | None = Field(default=None)


class Passage(BaseModel):
    """One citable passage of a version: its id and where it sits."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    chunk_id: str
    line_from: int
    line_to: int


class Passages(BaseModel):
    """The current version's text, and the passages it is cited by."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    content: str
    passages: list[Passage] = Field(default_factory=list)


class PlaceDocument(BaseModel):
    """Where a document sits, and whether it is put away."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    parent_id: str | None = Field(default=None)
    to_top: bool = Field(default=False)
    archived: bool | None = Field(default=None)


class PlaceHold(BaseModel):
    """PlaceHold"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    note: str = Field(default='')


class PostComment(BaseModel):
    """PostComment"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    version: int
    body: str
    quote: str = Field(default='')
    quote_start: int | None = Field(default=None)
    quote_end: int | None = Field(default=None)
    suggested_text: str | None = Field(default=None)
    parent_id: str | None = Field(default=None)


class PostReply(BaseModel):
    """A reply in an existing thread."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    body: str
    suggested_text: str | None = Field(default=None)


class ProjectDocuments(BaseModel):
    """Every document in a project the caller may open, by title."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    project: ProjectRow
    documents: list[SharedDocumentSummary] = Field(default_factory=list)


class ProjectLink(BaseModel):
    """`dependent_doc_id`'s current version was built on `source_doc_id`: a confirmed link."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    source_doc_id: str
    source_title: str = Field(default='')
    dependent_doc_id: str
    is_stale: bool = Field(default=False)


class ProjectLinks(BaseModel):
    """Every confirmed link into a project's documents the caller may open, at their current versions."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    links: list[ProjectLink] = Field(default_factory=list)
    hidden: int = Field(default=0)


class ProjectList(BaseModel):
    """ProjectList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    projects: list[ProjectRow] = Field(default_factory=list)


class ProjectRelation(BaseModel):
    """One current relation from a project's document, both ends named by the client's ids."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    type: str
    weight: float | None = Field(default=None)
    state: str
    stale: bool = Field(default=False)
    source_doc_id: str
    source_title: str
    target_doc_id: str
    target_title: str


class ProjectRelations(BaseModel):
    """ProjectRelations"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    relations: list[ProjectRelation]
    hidden: int = Field(default=0)


class ProjectRow(BaseModel):
    """One project, as everybody in the organisation may see it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    project_id: str
    name: str
    created_by: str
    created_at: datetime | None = Field(default=None)
    metadata_schema: dict[str, str] = Field(default_factory=dict)
    relation_types: dict[str, RelationType] = Field(default_factory=dict)


class ProjectStatus(BaseModel):
    """A project's header: what it holds, and what is waiting on somebody."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    project: ProjectRow
    document_count: int = Field(default=0)
    version_count: int = Field(default=0)
    stale_count: int = Field(default=0)
    pending_candidates: int = Field(default=0)
    search_available: bool = Field(default=False)


class ProjectTaken(BaseModel):
    """A 409 body: the name is in use, and this is the project that has it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    detail: str
    existing: ProjectRow


class RelationDecision(BaseModel):
    """RelationDecision"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    state: str
    reason: str = Field(default='')


class RelationDeclaration(BaseModel):
    """One relation a version declares: to the target document (its slug), at its head unless `target_n` says."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: str
    target: str
    target_n: int | None = Field(default=None)
    weight: float | None = Field(default=None)
    rationale: str = Field(default='')
    proposed: bool = Field(default=False)


class RelationEdge(BaseModel):
    """A relation with both ends named for the reader."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    source_id: str
    source_n: int
    target_id: str
    target_n: int
    target_hash: str
    type: str
    weight: float | None = Field(default=None)
    state: str
    rationale: str
    declared_by: str
    decided_by: str | None = Field(default=None)
    reason: str = Field(default='')
    stale: bool = Field(default=False)
    source_slug: str
    source_title: str
    target_slug: str
    target_title: str


class RelationEdges(BaseModel):
    """RelationEdges"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    relations: list[RelationEdge]


class RelationRow(BaseModel):
    """One relation, as stored, with whether its target has moved past the version it was declared against."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    source_id: str
    source_n: int
    target_id: str
    target_n: int
    target_hash: str
    type: str
    weight: float | None = Field(default=None)
    state: str
    rationale: str
    declared_by: str
    decided_by: str | None = Field(default=None)
    reason: str = Field(default='')
    stale: bool = Field(default=False)


class RelationType(BaseModel):
    """One relation type of a project's vocabulary, and what it means."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    description: str = Field(default='')


class RelationVocabulary(BaseModel):
    """A project's relation types and what each means; empty allows any type."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    types: dict[str, RelationType] = Field(default_factory=dict)


class Repin(BaseModel):
    """Repin"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    to_n: int


class ResolveComment(BaseModel):
    """ResolveComment"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    status: str
    resolved_in_n: int | None = Field(default=None)


class RoomMessage(BaseModel):
    """Anything a client sends on the socket."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: Any | None = Field(default=None)
    update: Any | None = Field(default=None)
    base_n: Any | None = Field(default=None)
    editing: Any | None = Field(default=None)
    token: Any | None = Field(default=None)


class RosterFrame(BaseModel):
    """Who is in the document now."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: Literal['roster'] = Field(default='roster')
    here: list[OccupantView] = Field(default=[])


class SaveDraft(BaseModel):
    """Write the edit in progress."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    content: str
    base_n: int = Field(default=0)


class SearchHit(BaseModel):
    """One passage, and where to find it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    chunk_id: str
    slug: str
    doc_id: str
    title: str
    text: str
    line_from: int
    line_to: int
    version_n: int
    score: float


class SearchResults(BaseModel):
    """SearchResults"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    hits: list[SearchHit] = Field(default_factory=list)
    available: bool = Field(default=True)


class SettleAsk(BaseModel):
    """Let them in, or do not."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    granted: bool


class SharedDocumentList(BaseModel):
    """SharedDocumentList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    items: list[SharedDocumentSummary] = Field(default_factory=list)
    total: int = Field(default=0)


class SharedDocumentPublish(BaseModel):
    """What a client may send when publishing."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    doc_id: str
    title: str
    kind: str = Field(default='note')
    version: int = Field(default=1)
    html: str
    exported_at: datetime | None = Field(default=None)
    author: str | None = Field(default=None)
    visibility: str = Field(default='private')
    audience: list[str] = Field(default_factory=list)
    project_id: str


class SharedDocumentPublished(BaseModel):
    """The publish response — the URL is the whole point of the call."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    url: str
    slug: str
    version: int


class SharedDocumentSummary(BaseModel):
    """One published snapshot, without its page body."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    doc_id: str
    title: str
    kind: str
    version: int
    visibility: str
    audience: list[str] = Field(default_factory=list)
    domain: str | None = Field(default=None)
    author: str | None = Field(default=None)
    url: str
    updated_at: datetime | None = Field(default=None)
    parent_id: str | None = Field(default=None)
    archived: bool = Field(default=False)
    metadata: dict[str, Any] = Field(default_factory=dict)
    writers: list[str] = Field(default_factory=list)
    open_comments: int = Field(default=0)
    total_comments: int = Field(default=0)


class SnapshotRequest(BaseModel):
    """Ask this client for the whole document."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: Literal['snapshot'] = Field(default='snapshot')


class StaleNode(BaseModel):
    """One out-of-date document in a tree."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document: Named
    head_n: int
    state: str
    depth: int
    moved: list[MovedSource] = Field(default_factory=list)
    waiting_on: list[Named] = Field(default_factory=list)
    hold: HoldView | None = Field(default=None)
    may_write: bool = Field(default=False)


class StaleQueue(BaseModel):
    """StaleQueue"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    rows: list[StaleRow] = Field(default_factory=list)


class StaleRow(BaseModel):
    """One of this person's documents standing on something that moved."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    edge_id: str
    dependent_slug: str
    dependent_doc_id: str = Field(default='')
    dependent_title: str
    dependent_n: int
    source_slug: str
    source_doc_id: str = Field(default='')
    source_title: str
    pinned_n: int
    source_head_n: int
    behind: int
    state: str = Field(default='needs_update')
    depth: int = Field(default=1)
    held_by: str = Field(default='')
    waiting_on: list[str] = Field(default_factory=list)
    tree_documents: int = Field(default=0)


class StaleTree(BaseModel):
    """What one document's out-of-date tree looks like, from that document."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document: Named
    state: str
    roots: list[Named] = Field(default_factory=list)
    nodes: list[StaleNode] = Field(default_factory=list)
    documents: int = Field(default=0)
    levels: int = Field(default=0)
    hidden: int = Field(default=0)
    hold: HoldView | None = Field(default=None)
    may_write: bool = Field(default=False)
    whole: bool = Field(default=False)


class TransferOwner(BaseModel):
    """Who the document should belong to next."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    user_id: str


class UnverifiedAncestor(BaseModel):
    """An ancestor that cannot be checked, said rather than skipped."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    ancestor_id: str
    ancestor_n: int
    why: str


class UpdateFolder(BaseModel):
    """A rename, a move, an archive, or any combination."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str | None = Field(default=None)
    parent_id: str | None = Field(default=None)
    to_top: bool = Field(default=False)
    archived: bool | None = Field(default=None)


class UpdateFrame(BaseModel):
    """One relayed change or caret position."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: Literal['edit', 'cursor']
    update: str | None = Field(default=None)


class ValidationError(BaseModel):
    """ValidationError"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    loc: list[str | int]
    msg: str
    type: str
    input: Any | None = Field(default=None)
    ctx: dict[str, Any] = Field(default_factory=dict)


class VersionList(BaseModel):
    """VersionList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    head_n: int
    versions: list[VersionRow] = Field(default_factory=list)


class VersionRow(BaseModel):
    """VersionRow"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    base_n: int
    content: str
    sources: dict[str, Any] = Field(default_factory=dict)
    author_email: str | None = Field(default=None)
    created_at: datetime | None = Field(default=None)


class WriterGrant(BaseModel):
    """WriterGrant"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    writers: list[str] = Field(default_factory=list)


AccessAsk.model_rebuild()
AccessAsks.model_rebuild()
AncestorBreak.model_rebuild()
AppendAccepted.model_rebuild()
AppendVersion.model_rebuild()
AskForAccess.model_rebuild()
BindFolder.model_rebuild()
ChainBreak.model_rebuild()
ChainReport.model_rebuild()
CitedPassage.model_rebuild()
CitedSource.model_rebuild()
Colleague.model_rebuild()
Colleagues.model_rebuild()
CommentList.model_rebuild()
CommentRow.model_rebuild()
CreateFolder.model_rebuild()
CreateProject.model_rebuild()
CypherAnswer.model_rebuild()
DecideEdge.model_rebuild()
DocumentPerson.model_rebuild()
DocumentRoster.model_rebuild()
DocumentTree.model_rebuild()
DraftFrame.model_rebuild()
DraftPublished.model_rebuild()
DraftState.model_rebuild()
EdgeEvidence.model_rebuild()
EdgeReview.model_rebuild()
Folder.model_rebuild()
FolderProject.model_rebuild()
FolderRow.model_rebuild()
GrantView.model_rebuild()
GraphCypherQuery.model_rebuild()
HTTPValidationError.model_rebuild()
HelloFrame.model_rebuild()
HoldEvent.model_rebuild()
HoldHistory.model_rebuild()
HoldReleased.model_rebuild()
HoldView.model_rebuild()
Lineage.model_rebuild()
LineageEdge.model_rebuild()
LockedDocument.model_rebuild()
MentionCandidate.model_rebuild()
MentionOptions.model_rebuild()
MetadataSchema.model_rebuild()
MovedSource.model_rebuild()
MyParagraph.model_rebuild()
Named.model_rebuild()
OccupantView.model_rebuild()
OrganisationApp.model_rebuild()
OrganisationApps.model_rebuild()
OwnerTransferred.model_rebuild()
Passage.model_rebuild()
Passages.model_rebuild()
PlaceDocument.model_rebuild()
PlaceHold.model_rebuild()
PostComment.model_rebuild()
PostReply.model_rebuild()
ProjectDocuments.model_rebuild()
ProjectLink.model_rebuild()
ProjectLinks.model_rebuild()
ProjectList.model_rebuild()
ProjectRelation.model_rebuild()
ProjectRelations.model_rebuild()
ProjectRow.model_rebuild()
ProjectStatus.model_rebuild()
ProjectTaken.model_rebuild()
RelationDecision.model_rebuild()
RelationDeclaration.model_rebuild()
RelationEdge.model_rebuild()
RelationEdges.model_rebuild()
RelationRow.model_rebuild()
RelationType.model_rebuild()
RelationVocabulary.model_rebuild()
Repin.model_rebuild()
ResolveComment.model_rebuild()
RoomMessage.model_rebuild()
RosterFrame.model_rebuild()
SaveDraft.model_rebuild()
SearchHit.model_rebuild()
SearchResults.model_rebuild()
SettleAsk.model_rebuild()
SharedDocumentList.model_rebuild()
SharedDocumentPublish.model_rebuild()
SharedDocumentPublished.model_rebuild()
SharedDocumentSummary.model_rebuild()
SnapshotRequest.model_rebuild()
StaleNode.model_rebuild()
StaleQueue.model_rebuild()
StaleRow.model_rebuild()
StaleTree.model_rebuild()
TransferOwner.model_rebuild()
UnverifiedAncestor.model_rebuild()
UpdateFolder.model_rebuild()
UpdateFrame.model_rebuild()
ValidationError.model_rebuild()
VersionList.model_rebuild()
VersionRow.model_rebuild()
WriterGrant.model_rebuild()
