"""Every shape the client API sends or answers, as a Pydantic model.

GENERATED from openapi.json by tools/codegen.py; do not edit.
"""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from doc_chain.refs import Ref, Slug, Subject


class ApproverKind(StrEnum):
    """Who an approver is."""

    PERSON = 'person'
    APP = 'app'
    SPACE = 'space'
    GROUP = 'group'


class BulkOutcome(StrEnum):
    """What one bulk item did."""

    CREATED = 'created'
    UPDATED = 'updated'
    UNCHANGED = 'unchanged'


class ComputedResult(StrEnum):
    """What a computed field's expression gives."""

    NUMBER = 'number'
    TEXT = 'text'
    DATE = 'date'
    BOOLEAN = 'boolean'


class DecisionState(StrEnum):
    """A version's decision state."""

    NOT_REQUIRED = 'not_required'
    PENDING = 'pending'
    APPROVED = 'approved'
    REJECTED = 'rejected'
    WITHDRAWN = 'withdrawn'
    EXPIRED = 'expired'


class DueKind(StrEnum):
    """Why a version is due."""

    AWAITING = 'awaiting'
    EXPIRES = 'expires'
    EXPIRED = 'expired'


class FieldType(StrEnum):
    """What a field holds."""

    TEXT = 'text'
    NUMBER = 'number'
    DATE = 'date'
    BOOLEAN = 'boolean'
    CHOICE = 'choice'
    PERSON = 'person'
    REFERENCE = 'reference'
    LINK = 'link'
    LIST = 'list'
    TABLE = 'table'
    COMPUTED = 'computed'
    JSON = 'json'


class ReadinessState(StrEnum):
    """Whether a document is ready to act on, worst first."""

    REJECTED = 'rejected'
    HALTED = 'halted'
    BLOCKED = 'blocked'
    PENDING = 'pending'
    STALE = 'stale'
    READY = 'ready'


class RelationDirection(StrEnum):
    """Which way a relation column reads: what a document relates to, or what relates to it."""

    OUT = 'out'
    IN = 'in'


class ResolvedStatus(StrEnum):
    """What a document id names now."""

    LIVE = 'live'
    DELETED = 'deleted'
    REMOVED = 'removed'
    UNKNOWN = 'unknown'


class WatchFires(StrEnum):
    """What a watch tells of."""

    ENTERING = 'entering'
    LEAVING = 'leaving'
    BOTH = 'both'
    CHANGED = 'changed'
    DECISIONS = 'decisions'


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


class AccessLogEntry(BaseModel):
    """AccessLogEntry"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str
    name: str
    change: str
    can: str
    cause: str
    by: str
    at: datetime


class AccessRuleInput(BaseModel):
    """Grants `who` `grants` on the type's documents, those `when` holds for."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    who: Subject
    grants: str
    when: ConditionInput | None = Field(default=None)


class AccessRuleOutput(BaseModel):
    """Grants `who` `grants` on the type's documents, those `when` holds for."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    who: str
    grants: str
    when: ConditionOutput | None = Field(default=None)


class AddMember(BaseModel):
    """Somebody in the organisation by user id or address, or an app by `app:<id>`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    member: Subject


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
    halted: str = Field(default='')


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
    files: list[str] | None = Field(default=None)
    session_id: str | None = Field(default=None)


class ApprovalPolicyInput(BaseModel):
    """Who decides on a document, and how many must agree; or `stages`, each in turn."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    approvers: list[Approver] = Field(default_factory=list)
    rule: Literal['any', 'all'] | AtLeast = Field(default='any')
    stages: list[ApprovalStageInput] = Field(default_factory=list)
    reasons: Reasons | None = Field(default=None)
    valid_for_days: int | None = Field(default=None)


class ApprovalPolicyOutput(BaseModel):
    """Who decides on a document, and how many must agree; or `stages`, each in turn."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    approvers: list[Approver] = Field(default_factory=list)
    rule: Literal['any', 'all'] | AtLeast = Field(default='any')
    stages: list[ApprovalStageOutput] = Field(default_factory=list)
    reasons: Reasons | None = Field(default=None)
    valid_for_days: int | None = Field(default=None)


class ApprovalStageInput(BaseModel):
    """One step of an approval in order: its approvers, and how many of them must agree."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    approvers: list[Approver]
    rule: Literal['any', 'all'] | AtLeast = Field(default='any')


class ApprovalStageOutput(BaseModel):
    """One step of an approval in order: its approvers, and how many of them must agree."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    approvers: list[Approver]
    rule: Literal['any', 'all'] | AtLeast = Field(default='any')


class Approver(BaseModel):
    """A person (by user id), an app (by app id), an app's end user (`<app id>/<their id>`), or a project group."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    kind: ApproverKind
    id: Ref


class AskForAccess(BaseModel):
    """A request to be let in — for yourself, or for a colleague."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str = Field(default='')
    note: str = Field(default='')


class AtLeast(BaseModel):
    """At least `at_least` of the approvers."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    at_least: int


class Basis(BaseModel):
    """One input a decision rested on, as the decider saw it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document_id: str
    n: int
    chain_hash: str
    state: str


class BatchedQuery(BaseModel):
    """One query of a batch: its text and its own parameters."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    cypher: str
    parameters: dict[str, Any] = Field(default_factory=dict)


class BatchedSavedQuery(BaseModel):
    """One saved query of a batch: its name and its own parameters."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    parameters: dict[str, Any] = Field(default_factory=dict)


class BatchedSql(BaseModel):
    """One statement of a batch: its text and its own parameters."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    sql: str
    parameters: dict[str, Any] = Field(default_factory=dict)


class Below(BaseModel):
    """One document below another: how far down, how it is reached, its decision and its readiness."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document_id: str = Field(default='')
    doc_id: str = Field(default='')
    slug: str = Field(default='')
    title: str = Field(default='')
    depth: int
    via: str
    decision: DecisionState
    readiness: ReadinessState


class BiAppGrantView(BaseModel):
    """BiAppGrantView"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    app_id: str
    granted_by: str
    granted_at: datetime


class BiAppGrants(BaseModel):
    """The apps that may manage BI logins: each its own."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    apps: list[BiAppGrantView]


class BiBrokenView(BaseModel):
    """A custom view the last build or pass could not make, and what Postgres said."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    error: str


class BiColumnName(BaseModel):
    """The column a field is in, kept whatever the field is renamed to: by the field's permanent id."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    field_id: Ref
    column: str


class BiCondition(BaseModel):
    """A field's value the login may read: one of `values`, as its column reads as text (a list: any of them)."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    field: str
    values: list[str]


class BiConfigChange(BaseModel):
    """The next configuration, against the version it was read at (0 when there was none)."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    config: BiConfigInput
    if_version: int


class BiConfigInput(BaseModel):
    """What the organisation's BI export holds beyond its defaults; empty, every type and field as it is."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    types: list[BiTypeConfigInput] = Field(default_factory=list)


class BiConfigOutput(BaseModel):
    """What the organisation's BI export holds beyond its defaults; empty, every type and field as it is."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    types: list[BiTypeConfigOutput] = Field(default_factory=list)


class BiConfigView(BaseModel):
    """The configuration, and the version a change is made against."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    config: BiConfigOutput
    version: int


class BiLimitsInput(BaseModel):
    """What a login may read: the types listed, nothing else."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    types: list[BiTypeLimit] = Field(default_factory=list)


class BiLimitsOutput(BaseModel):
    """What a login may read: the types listed, nothing else."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    types: list[BiTypeLimit] = Field(default_factory=list)


class BiLogin(BaseModel):
    """Where a BI tool connects, and as whom."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    host: str
    port: int
    database: str
    user: str
    password: str = Field(default='')


class BiLoginChange(BaseModel):
    """A login's load limits; what is left out stays."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    connection_limit: int | None = Field(default=None)
    statement_timeout_seconds: int | None = Field(default=None)


class BiLoginCreate(BaseModel):
    """A new login: its name, what it may read, and its load limits (the defaults when left out)."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    limits: BiLimitsInput | None = Field(default=None)
    connection_limit: int | None = Field(default=None)
    statement_timeout_seconds: int | None = Field(default=None)


class BiLoginEventView(BaseModel):
    """One change: to which login, what, by whom, when."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    login: str
    action: str
    detail: dict[str, Any]
    by: str
    at: datetime


class BiLoginHistory(BaseModel):
    """BiLoginHistory"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    events: list[BiLoginEventView]


class BiLoginList(BaseModel):
    """BiLoginList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    logins: list[BiLoginView]


class BiLoginView(BaseModel):
    """A login: where it connects and as whom, what it may read, and who made it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    host: str
    port: int
    database: str
    user: str
    schema_name: str
    limits: BiLimitsOutput
    connection_limit: int
    statement_timeout_seconds: int
    enabled: bool
    created_by: str
    created_by_app: str
    created_at: datetime
    password: str = Field(default='')


class BiRelationColumn(BaseModel):
    """A column on a type's table holding the documents its documents relate to by `type`: the targets (`out`) or
    the documents pointing at them (`in`), as a list of document ids.
    """

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: str
    column: str
    direction: RelationDirection = Field(default=RelationDirection.OUT)


class BiStatus(BaseModel):
    """Whether the export is on, where it is read, and what it holds."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    enabled: bool
    login: BiLogin | None = Field(default=None)
    tables: list[str] = Field(default_factory=list)
    built_at: datetime | None = Field(default=None)
    building: bool = Field(default=False)
    behind: int = Field(default=0)
    views: list[str] = Field(default_factory=list)
    broken_views: list[BiBrokenView] = Field(default_factory=list)
    heartbeat: datetime | None = Field(default=None)
    last_pass_at: datetime | None = Field(default=None)


class BiTypeConfigInput(BaseModel):
    """How one type's table is made."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type_id: Ref
    exclude_fields: list[str] = Field(default_factory=list)
    relation_columns: list[BiRelationColumn] = Field(default_factory=list)
    column_names: list[BiColumnName] = Field(default_factory=list)


class BiTypeConfigOutput(BaseModel):
    """How one type's table is made."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type_id: str
    exclude_fields: list[str] = Field(default_factory=list)
    relation_columns: list[BiRelationColumn] = Field(default_factory=list)
    column_names: list[BiColumnName] = Field(default_factory=list)


class BiTypeLimit(BaseModel):
    """A type the login may read: every document of it, or only those meeting every condition."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type_id: Ref
    conditions: list[BiCondition] = Field(default_factory=list)


class BiView(BaseModel):
    """A custom view the organisation keeps in its `bi` schema, made again at every build."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    sql: str
    created_by_app: str = Field(default='')
    updated_by: str = Field(default='')
    updated_at: datetime | None = Field(default=None)


class BiViewChange(BaseModel):
    """A custom view's query: one SELECT over the `bi` schema."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    sql: str


class BindFolder(BaseModel):
    """Join this folder to a project: after a choice, a search, or `/docchain project use <name>`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    machine_id: str
    path: str
    remote: str | None = Field(default=None)
    project_id: Ref


class Blocked(BaseModel):
    """A document whose current values a definition change would not keep."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document_id: str
    title: str = Field(default='')
    field: str
    detail: str


class BlockedBy(BaseModel):
    """Every undecided or red version above a document, with the path to it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    versions: list[Upstream] = Field(default_factory=list)
    hidden: int = Field(default=0)


class BulkAccess(BaseModel):
    """BulkAccess"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    documents: list[BulkDocumentAccess]


class BulkAccessDone(BaseModel):
    """BulkAccessDone"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slugs: list[str]
    refused: list[BulkRefused] = Field(default_factory=list)
    dry_run: bool = Field(default=False)


class BulkDelete(BaseModel):
    """BulkDelete"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slugs: list[Slug]


class BulkDeleted(BaseModel):
    """BulkDeleted"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slugs: list[str]
    refused: list[BulkRefused] = Field(default_factory=list)
    dry_run: bool = Field(default=False)


class BulkDocument(BaseModel):
    """One document to publish, and what its first version says, if anything."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    doc_id: str
    title: str
    kind: str = Field(default='note')
    html: str = Field(default='<p></p>')
    visibility: str = Field(default='private')
    audience: list[Subject] = Field(default_factory=list)
    writers: list[Subject] | None = Field(default=None)
    type: str | None = Field(default=None)
    content: str | None = Field(default=None)
    metadata: dict[str, Any] | None = Field(default=None)
    relations: list[RelationDeclaration] | None = Field(default=None)


class BulkDocumentAccess(BaseModel):
    """One document's readers to add and writers to set."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: Slug
    readers: list[Subject] = Field(default_factory=list)
    writers: list[Subject] | None = Field(default=None)


class BulkDocumentDone(BaseModel):
    """BulkDocumentDone"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    doc_id: str
    slug: str
    n: int = Field(default=0)
    outcome: BulkOutcome = Field(default=BulkOutcome.CREATED)


class BulkDocuments(BaseModel):
    """BulkDocuments"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    documents: list[BulkDocument]


class BulkDocumentsDone(BaseModel):
    """BulkDocumentsDone"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    documents: list[BulkDocumentDone]
    refused: list[BulkRefused] = Field(default_factory=list)
    dry_run: bool = Field(default=False)


class BulkMove(BaseModel):
    """One document moved along one of its type's transitions."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: Slug
    to: str
    reason: str = Field(default='')


class BulkMoveDone(BaseModel):
    """BulkMoveDone"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    state: str


class BulkMoves(BaseModel):
    """BulkMoves"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    moves: list[BulkMove]


class BulkMovesDone(BaseModel):
    """BulkMovesDone"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    moves: list[BulkMoveDone]
    refused: list[BulkRefused] = Field(default_factory=list)
    dry_run: bool = Field(default=False)


class BulkRefused(BaseModel):
    """An item a call that keeps going left out: by its place, with what its single request would have answered."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    i: int
    name: str
    status: int
    detail: str


class BulkVersion(BaseModel):
    """The next version of one document."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: Slug
    base_n: int
    content: str
    metadata: dict[str, Any] | None = Field(default=None)
    relations: list[RelationDeclaration] | None = Field(default=None)
    files: list[str] | None = Field(default=None)


class BulkVersionDone(BaseModel):
    """BulkVersionDone"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    n: int
    head_n: int


class BulkVersions(BaseModel):
    """BulkVersions"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    versions: list[BulkVersion]


class BulkVersionsDone(BaseModel):
    """BulkVersionsDone"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    versions: list[BulkVersionDone]
    refused: list[BulkRefused] = Field(default_factory=list)
    dry_run: bool = Field(default=False)


class CarryRuleInput(BaseModel):
    """A carrying rule as a person writes it: by names."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    grants: str = Field(default='read')
    to: str
    fields: list[str]
    via: list[str]
    hops: int = Field(default=1)
    from_: list[str] = Field(default_factory=list, alias='from')
    when: ConditionInput | None = Field(default=None)


class CarryRuleOutput(BaseModel):
    """A carrying rule as a person writes it: by names."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    grants: str = Field(default='read')
    to: str
    fields: list[str]
    via: list[str]
    hops: int = Field(default=1)
    from_: list[str] = Field(default_factory=list, alias='from')
    when: ConditionOutput | None = Field(default=None)


class Carrying(BaseModel):
    """A project's carrying rules (`docs/ACCESS_RULES.md`, "Carrying by named fields")."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    rules: list[CarryRuleInput] = Field(default_factory=list)


class CarryingView(BaseModel):
    """CarryingView"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    rules: list[CarryRuleOutput]
    warnings: list[str] = Field(default_factory=list)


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
    decisions: LedgerReport | None = Field(default=None)


class ChangeType(BaseModel):
    """The type's next definition, against the version it was read at."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    definition: TypeDefinitionInput
    if_version: int


class ChoiceDetailInput(BaseModel):
    """One choice, by its key: what people see, a number, whether it is still offered."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    key: str
    label: str = Field(default='')
    value: float | str | None = Field(default=None)
    retired: bool = Field(default=False)


class ChoiceDetailOutput(BaseModel):
    """One choice, by its key: what people see, a number, whether it is still offered."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    key: str
    label: str = Field(default='')
    value: str | None = Field(default=None)
    retired: bool = Field(default=False)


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


class ConditionInput(BaseModel):
    """Exactly one of: `all`, `any`, `not`, a field comparison, `state`, or `within`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    all: list[ConditionInput] | None = Field(default=None)
    any: list[ConditionInput] | None = Field(default=None)
    not_: ConditionInput | None = Field(default=None, alias='not')
    field: str | None = Field(default=None)
    op: Literal['eq', 'ne', 'in', 'lt', 'lte', 'gt', 'gte', 'is_null'] | None = Field(default=None)
    value: Any | None = Field(default=None)
    state: list[str] | None = Field(default=None)
    within: Within | None = Field(default=None)


class ConditionOutput(BaseModel):
    """Exactly one of: `all`, `any`, `not`, a field comparison, `state`, or `within`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    all: list[ConditionOutput] | None = Field(default=None)
    any: list[ConditionOutput] | None = Field(default=None)
    not_: ConditionOutput | None = Field(default=None, alias='not')
    field: str | None = Field(default=None)
    op: Literal['eq', 'ne', 'in', 'lt', 'lte', 'gt', 'gte', 'is_null'] | None = Field(default=None)
    value: Any | None = Field(default=None)
    state: list[str] | None = Field(default=None)
    within: Within | None = Field(default=None)


class CreateFolder(BaseModel):
    """A folder to make, and optionally the id it already has."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    parent_id: Ref | None = Field(default=None)
    folder_id: Ref = Field(default='')


class CreateProject(BaseModel):
    """A name somebody typed."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str


class CurrentApprovalStage(BaseModel):
    """The first stage still waiting for approvals on the head version."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    approvers: list[NamedApprover] = Field(default_factory=list)


class CypherAnswer(BaseModel):
    """What a query returned, or why it did not run."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    columns: list[str] = Field(default_factory=list)
    rows: list[dict[str, Any]] = Field(default_factory=list)
    truncated: bool = Field(default=False)
    error: str = Field(default='')
    retry_after: float | None = Field(default=None)


class DecideEdge(BaseModel):
    """DecideEdge"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    state: str


class DecisionEntry(BaseModel):
    """One ledger entry as a reader sees it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    seq: int
    kind: str
    version_n: int
    actor_kind: str
    actor_id: str
    actor_name: str = Field(default='')
    acting_for: str = Field(default='')
    device_key_id: str = Field(default='')
    signed_payload: str = Field(default='')
    signature: str = Field(default='')
    reason: str = Field(default='')
    basis: list[Basis] = Field(default_factory=list)
    policy: ApprovalPolicyOutput | None = Field(default=None)
    policy_source: str = Field(default='')
    valid_until: datetime | None = Field(default=None)
    created_at: datetime
    entry_hash: str


class DecisionMark(BaseModel):
    """A `decided` event's ledger entry: its place in the document's ledger, and what it decided."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    seq: int
    kind: str


class DecisionReason(BaseModel):
    """Why, where the policy asks for a reason; and, for a decision signed on a phone, the signature."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    reason: str = Field(default='')
    device_key_id: Ref = Field(default='')
    signed_payload: str = Field(default='')
    signature: str = Field(default='')


class DefinedType(BaseModel):
    """A type as `define` left it, and what that took."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: DocumentType
    outcome: Literal['created', 'unchanged', 'changed']


class DeletedDocument(BaseModel):
    """A document marked deleted, as its deleter may see it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    doc_id: str = Field(default='')
    title: str
    project_id: str | None = Field(default=None)
    type_id: str | None = Field(default=None)
    deleted_at: datetime
    deleted_by: str


class DeletedDocuments(BaseModel):
    """A page of documents marked deleted, the latest first; `next` asks for the page after it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    documents: list[DeletedDocument] = Field(default_factory=list)
    next: datetime | None = Field(default=None)


class DeletedFieldInput(BaseModel):
    """A field taken off a type: hidden from every read, filter, graph and export, its values kept in the
    versions.
    """

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    field: FieldDefinitionInput
    deleted_at: datetime
    deleted_by: str = Field(default='')


class DeletedFieldOutput(BaseModel):
    """A field taken off a type: hidden from every read, filter, graph and export, its values kept in the
    versions.
    """

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    field: FieldDefinitionOutput
    deleted_at: datetime
    deleted_by: str = Field(default='')


class DeletedSlugs(BaseModel):
    """Documents to undelete or purge together, by slug."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slugs: list[Slug]


class DocumentAccessLog(BaseModel):
    """DocumentAccessLog"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    entries: list[AccessLogEntry] = Field(default_factory=list)


class DocumentAccessView(BaseModel):
    """DocumentAccessView"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    people: list[WhoHasAccess] = Field(default_factory=list)


class DocumentDecisions(BaseModel):
    """A document's decisions: its policy, each version's state, and the whole ledger."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    head_n: int
    policy: ApprovalPolicyOutput | None = Field(default=None)
    policy_source: str = Field(default='')
    state: DecisionState
    versions: list[VersionDecision] = Field(default_factory=list)
    entries: list[DecisionEntry] = Field(default_factory=list)
    approvers: list[NamedApprover] = Field(default_factory=list)
    current_stage: CurrentApprovalStage | None = Field(default=None)
    yours: YourDecisions | None = Field(default=None)


class DocumentPerson(BaseModel):
    """One named person on a document, and what they may do."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str
    user_id: str = Field(default='')
    email: str = Field(default='')
    name: str = Field(default='')
    role: str = Field(default='reader')
    is_app: bool = Field(default=False)
    is_group: bool = Field(default=False)
    is_space: bool = Field(default=False)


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


class DocumentType(BaseModel):
    """A project's type, at its current definition."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    project_id: str
    version: int
    definition: TypeDefinitionOutput
    updated_by: str = Field(default='')
    updated_at: datetime | None = Field(default=None)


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


class DueDecision(BaseModel):
    """One head version that needs a decision, now or by a date."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document_id: str
    slug: str
    title: str
    n: int
    kind: DueKind
    at: datetime | None = Field(default=None)
    approvers: list[str] = Field(default_factory=list)


class DueDecisions(BaseModel):
    """What is due, the soonest expiry first, then what awaits a decision."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    rows: list[DueDecision] = Field(default_factory=list)


class DueMoment(BaseModel):
    """`days` after (before, when negative) a document's date field (`field:<name>`) or the time it entered its
    state (`state`), at a specific time of day in a time zone.
    """

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    of: str
    days: int
    zone: str = Field(default='UTC')
    at: str | None = Field(default=None)
    every_days: int | None = Field(default=None)
    late: bool = Field(default=False)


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


class ErasedDocuments(BaseModel):
    """How many deleted documents' tombstones were erased."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    erased: int


class ExportAsked(BaseModel):
    """What to export: every document the caller may see in a project, of a type, or that their own query names."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    project_id: Ref | None = Field(default=None)
    type: str | None = Field(default=None)
    cypher: str | None = Field(default=None)
    parameters: dict[str, Any] = Field(default_factory=dict)


class ExportPage(BaseModel):
    """ExportPage"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    export_id: str
    count: int
    expires_at: datetime
    items: list[ExportedVersion]
    next_after: int | None = Field(default=None)


class ExportStarted(BaseModel):
    """ExportStarted"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    export_id: str
    count: int
    created_at: datetime
    expires_at: datetime


class ExportedVersion(BaseModel):
    """One document of an export, as its pinned version holds it; `removed` once the document is gone."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    i: int
    document_id: str
    n: int
    removed: bool = Field(default=False)
    slug: str = Field(default='')
    title: str = Field(default='')
    created_at: datetime | None = Field(default=None)
    author_id: str = Field(default='')
    acting_for: str = Field(default='')
    chain_hash: str = Field(default='')
    values: dict[str, Any] = Field(default={})
    content: str | None = Field(default=None)


class FieldDefinitionInput(BaseModel):
    """One field of a type."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str | None = Field(default=None)
    name: str
    label: str = Field(default='')
    description: str = Field(default='')
    type: FieldType
    required: bool = Field(default=False)
    filterable: bool = Field(default=False)
    default: Any | None = Field(default=None)
    multiline: bool = Field(default=False)
    scale: int = Field(default=2)
    with_time: bool = Field(default=False)
    choices: list[str] = Field(default_factory=list)
    choice_details: list[ChoiceDetailInput] = Field(default_factory=list)
    fixed_choices: bool = Field(default=False)
    removed_choices: list[str] = Field(default_factory=list)
    multiple: bool = Field(default=False)
    system: str = Field(default='')
    grants: Literal['', 'read', 'write'] = Field(default='')
    columns: list[FieldDefinitionInput] = Field(default_factory=list)
    unique: bool = Field(default=False)
    expression: str = Field(default='')
    result: ComputedResult = Field(default=ComputedResult.NUMBER)
    json_schema: dict[str, Any] | None = Field(default=None)
    group: str = Field(default='')
    protected: bool = Field(default=False)
    retired: bool = Field(default=False)
    library: bool = Field(default=False)
    writers: list[Subject] = Field(default_factory=list)


class FieldDefinitionOutput(BaseModel):
    """One field of a type."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str | None = Field(default=None)
    name: str
    label: str = Field(default='')
    description: str = Field(default='')
    type: FieldType
    required: bool = Field(default=False)
    filterable: bool = Field(default=False)
    default: Any | None = Field(default=None)
    multiline: bool = Field(default=False)
    scale: int = Field(default=2)
    with_time: bool = Field(default=False)
    choices: list[str] = Field(default_factory=list)
    choice_details: list[ChoiceDetailOutput] = Field(default_factory=list)
    fixed_choices: bool = Field(default=False)
    removed_choices: list[str] = Field(default_factory=list)
    multiple: bool = Field(default=False)
    system: str = Field(default='')
    grants: Literal['', 'read', 'write'] = Field(default='')
    columns: list[FieldDefinitionOutput] = Field(default_factory=list)
    unique: bool = Field(default=False)
    expression: str = Field(default='')
    result: ComputedResult = Field(default=ComputedResult.NUMBER)
    json_schema: dict[str, Any] | None = Field(default=None)
    group: str = Field(default='')
    protected: bool = Field(default=False)
    retired: bool = Field(default=False)
    library: bool = Field(default=False)
    writers: list[str] = Field(default_factory=list)


class FieldGroup(BaseModel):
    """A named group of a type's fields, shown together; groups show in the order the type lists them."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    label: str = Field(default='')
    description: str = Field(default='')


class FieldLibrary(BaseModel):
    """FieldLibrary"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    fields: list[LibraryField] = Field(default_factory=list)


class FieldValue(BaseModel):
    """One field of a typed document, with its value."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    field: FieldDefinitionOutput
    value: Any | None = Field(default=None)
    missing: bool = Field(default=False)


class FileLink(BaseModel):
    """Where a file opens, for a minute."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    url: str
    expires_at: datetime
    name: str
    size: int
    content_type: str


class FileList(BaseModel):
    """FileList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    files: list[FileRow]


class FileRow(BaseModel):
    """A file of a document."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    content_type: str
    size: int
    sha256: str
    checked: str
    stored: bool
    current: bool = Field(default=False)
    about: str = Field(default='')
    added_by: str = Field(default='')
    added_at: datetime | None = Field(default=None)
    removed_at: datetime | None = Field(default=None)
    removed_why: str = Field(default='')


class FileStoreShown(BaseModel):
    """The connected store, without its credentials: those are never answered."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    endpoint: str
    region: str
    bucket: str
    folder: str
    updated_by: str
    updated_at: datetime


class FileStoreStatus(BaseModel):
    """Whether files can be added, and for an organisation's admin, where they go and what waits."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    connected: bool
    max_bytes: int
    scanned: bool
    store: FileStoreShown | None = Field(default=None)
    files: int | None = Field(default=None)
    bytes: int | None = Field(default=None)
    waiting: int | None = Field(default=None)
    waiting_since: datetime | None = Field(default=None)
    waiting_error: str = Field(default='')


class FiredMoment(BaseModel):
    """Which of a watch's moments a `due` event is of: its place in the watch's `due` list, and what it counted
    from.
    """

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    index: int
    of: str
    days: int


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


class GraphConnection(BaseModel):
    """How to reach a graph: checked by connecting before it is kept."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    uri: str
    username: str = Field(default='neo4j')
    password: str
    database: str = Field(default='neo4j')


class GraphCypherAnswers(BaseModel):
    """Each query's answer, in the order asked; a query refused or failed says why in its own `error`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    answers: list[CypherAnswer]


class GraphCypherBatch(BaseModel):
    """Several queries answered as one, from one reading of what the caller may see: a dashboard's widgets."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    queries: list[BatchedQuery]
    project_id: Ref | None = Field(default=None)
    max_rows: int | None = Field(default=None)
    timeout: float | None = Field(default=None)


class GraphCypherQuery(BaseModel):
    """A read-only query, its parameters, and where it reads."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    cypher: str
    parameters: dict[str, Any] = Field(default_factory=dict)
    project_id: Ref | None = Field(default=None)
    semantic_query: str = Field(default='')
    max_rows: int | None = Field(default=None)
    timeout: float | None = Field(default=None)


class GraphShown(BaseModel):
    """An organisation's graph as the settings page shows it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    org_id: str
    configured: bool
    uri: str = Field(default='')
    username: str = Field(default='')
    database: str = Field(default='')
    updated_by: str = Field(default='')
    updated_at: datetime | None = Field(default=None)


class Group(BaseModel):
    """A project's group, or the organisation's, and who is in it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    project_id: str
    name: str
    label: str = Field(default='')
    members: list[str] = Field(default_factory=list)


class GroupChange(BaseModel):
    """One change to a group."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    action: str
    subject: str
    by: str
    at: datetime


class GroupHistory(BaseModel):
    """GroupHistory"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    changes: list[GroupChange] = Field(default_factory=list)


class GroupList(BaseModel):
    """GroupList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    groups: list[Group] = Field(default_factory=list)


class GroupName(BaseModel):
    """A group's name (lowercase, permanent in nothing but spelling) and label."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    label: str = Field(default='')


class GroupRefusal(BaseModel):
    """GroupRefusal"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    detail: str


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


class Impact(BaseModel):
    """Everything that rests on a document, however far down."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    documents: list[Below] = Field(default_factory=list)
    hidden: int = Field(default=0)
    truncated: bool = Field(default=False)


class KnownFileRow(BaseModel):
    """A file with the document it is on."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    size: int
    content_type: str
    about: str
    added_by: str
    added_at: datetime
    slug: str
    title: str


class KnownFiles(BaseModel):
    """KnownFiles"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    files: list[KnownFileRow]
    next: str = Field(default='')


class LedgerBreak(BaseModel):
    """The first entry of a ledger that does not hold."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    seq: int
    kind: str
    detail: str


class LedgerReport(BaseModel):
    """One document's ledger, walked."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    entries: int = Field(default=0)
    head_seq: int = Field(default=0)
    head_hash: str = Field(default='')
    broken: LedgerBreak | None = Field(default=None)


class Libraries(BaseModel):
    """Libraries"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    published: list[PublishedLibrary] = Field(default_factory=list)
    offered: list[OfferedLibrary] = Field(default_factory=list)


class LibraryField(BaseModel):
    """A field of a project's field library, and the types using it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    definition: FieldDefinitionOutput
    version: int
    used_by: list[str] = Field(default_factory=list)


class LibraryFieldChange(BaseModel):
    """A field of the project's library, against the version it was read at (0 for a new one)."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    definition: FieldDefinitionInput
    if_version: int = Field(default=0)


class LibraryView(BaseModel):
    """LibraryView"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    org_id: str
    project_id: str
    newest_release: int = Field(default=0)
    allowed_organisations: list[str] = Field(default_factory=list)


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


class MayAnswer(BaseModel):
    """Which documents a caller may take an action on: the rest refused, a document they may not read among them."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    action: str
    allowed: list[str]
    refused: list[str]


class MayAsked(BaseModel):
    """Whether the caller may take one of a type's own actions on these documents."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    action: str
    documents: list[str]
    person: str = Field(default='')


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


class Move(BaseModel):
    """Move a typed document to another of its type's states."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    to: str
    reason: str = Field(default='')


class MoveView(BaseModel):
    """A transition out of the document's current state, and whether the reader may make it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    to: str
    to_label: str = Field(default='')
    label: str = Field(default='')
    allowed: bool
    why: str = Field(default='')
    reason: str = Field(default='optional')
    requires_approval: bool = Field(default=False)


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


class NamedApprover(BaseModel):
    """An approver with the name to show."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    kind: str
    id: str
    identity: str
    name: str


class NewFile(BaseModel):
    """A file about to be sent."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    content_type: str = Field(default='application/octet-stream')
    size: int | None = Field(default=None)
    about: str = Field(default='')


class NewFileStore(BaseModel):
    """A bucket to connect."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    endpoint: str
    region: str = Field(default='us-east-1')
    bucket: str
    folder: str = Field(default='docchain')
    access_key: str
    secret_key: str


class NewLibrary(BaseModel):
    """NewLibrary"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str = Field(default='')
    allowed_organisations: list[str] = Field(default_factory=list)


class NewRelease(BaseModel):
    """NewRelease"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    notes: str = Field(default='')
    document_versions: dict[str, int] = Field(default_factory=dict)


class NewReplica(BaseModel):
    """NewReplica"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    uri: str
    username: str = Field(default='neo4j')
    password: str
    database: str = Field(default='neo4j')
    name: str


class NewWatch(BaseModel):
    """A condition over documents, and who is told when a document starts or stops meeting it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    project_id: Ref | None = Field(default=None)
    type_id: Ref | None = Field(default=None)
    document_ids: list[Ref] = Field(default_factory=list)
    condition: ConditionInput | None = Field(default=None)
    fires: WatchFires = Field(default=WatchFires.ENTERING)
    fields: list[str] = Field(default_factory=list)
    due: list[DueMoment] = Field(default_factory=list)
    skip_actor: bool = Field(default=False)
    notify: list[Subject] = Field(default_factory=list)


class NotUndeleted(BaseModel):
    """A document not undeleted, and why."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    reason: str


class OccupantView(BaseModel):
    """One person in a document, as every other person sees them."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    user_id: str = Field(default='')
    name: str = Field(default='')
    email: str = Field(default='')
    session_id: str = Field(default='')
    colour: str = Field(default='')
    editing: bool = Field(default=False)


class OfferedLibrary(BaseModel):
    """A library offered to the caller's organisation, and where it is held there, once accepted."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    org_id: str
    project_id: str
    newest_release: int = Field(default=0)
    allowed_organisations: list[str] = Field(default_factory=list)
    accepted: bool = Field(default=False)
    copy_project_id: str = Field(default='')
    release_n: int = Field(default=0)
    error: str = Field(default='')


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


class OrganisationStorage(BaseModel):
    """An organisation's graph as DocChain keeps it: never the password."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    org_id: str
    name: str
    graph: GraphShown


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
    parent_id: Ref | None = Field(default=None)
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
    parent_id: Ref | None = Field(default=None)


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
    next: str | None = Field(default=None)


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
    carrying: list[StoredCarryRule] = Field(default_factory=list)
    saved_query_saver_ids: list[str] = Field(default_factory=list)
    locked_by: str = Field(default='')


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


class PublishedLibrary(BaseModel):
    """A library of the caller's organisation: to whom it is offered, its releases, who holds which."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    org_id: str
    project_id: str
    newest_release: int = Field(default=0)
    allowed_organisations: list[str] = Field(default_factory=list)
    offered_to: list[str] = Field(default_factory=list)
    releases: list[ReleaseView] = Field(default_factory=list)
    subscribers: list[SubscriberView] = Field(default_factory=list)


class PurgeAnswer(BaseModel):
    """What was purged, ends of chains first; or, refused, what blocks it and nothing purged."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    purged: list[PurgedDocument] = Field(default_factory=list)
    blocked: list[PurgeBlock] = Field(default_factory=list)
    dry_run: bool = Field(default=False)


class PurgeBlock(BaseModel):
    """Why one document cannot be purged now."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    title: str
    reason: str


class PurgedDocument(BaseModel):
    """A document purged, or that would be."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    slug: str
    title: str


class Readiness(BaseModel):
    """A document's readiness, and why."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    state: ReadinessState
    decision: DecisionState
    head_n: int
    causes: list[Upstream] = Field(default_factory=list)
    blocked_by: list[Upstream] = Field(default_factory=list)
    requires_unapproved: list[Upstream] = Field(default_factory=list)
    built_on_pending: list[Upstream] = Field(default_factory=list)
    required_by: int = Field(default=0)
    hidden: int = Field(default=0)


class Reasons(BaseModel):
    """Whether each kind of decision must give a reason."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    approve: Literal['optional', 'required'] = Field(default='optional')
    reject: Literal['optional', 'required'] = Field(default='required')
    withdraw: Literal['optional', 'required'] = Field(default='required')


class Recipient(BaseModel):
    """One person an event tells: their igni user id and address (an app's member id, for an app in a group)."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    user_id: str
    email: str = Field(default='')


class Recipients(BaseModel):
    """The people an event tells, in user id order, and whether there are more after them."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    recipients: list[Recipient]
    more: bool


class RelationDecision(BaseModel):
    """RelationDecision"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    state: str
    reason: str = Field(default='')


class RelationDeclaration(BaseModel):
    """One relation a version declares: to the target document (its slug), at its head unless `target_n` says."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: str
    target: Slug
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
    carries_access: Literal['', 'read', 'write'] = Field(default='')


class RelationVocabulary(BaseModel):
    """A project's relation types and what each means; empty allows any type."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    types: dict[str, RelationType] = Field(default_factory=dict)


class ReleaseView(BaseModel):
    """ReleaseView"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    notes: str
    documents: int
    released_at: datetime


class Repin(BaseModel):
    """Repin"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    to_n: int


class ReplicaShown(BaseModel):
    """A replica as the settings page shows it: never the password."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    uri: str
    username: str
    database: str
    state: str
    error: str = Field(default='')
    updated_at: datetime | None = Field(default=None)


class ResolveComment(BaseModel):
    """ResolveComment"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    status: str
    resolved_in_n: int | None = Field(default=None)


class ResolveDocuments(BaseModel):
    """Document ids, as a relation or a field holds them."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    ids: list[str]


class ResolvedDocument(BaseModel):
    """One id: a document you may open, one that was deleted, or neither (or one you may not open)."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    status: ResolvedStatus
    slug: str = Field(default='')
    title: str = Field(default='')
    removed_at: datetime | None = Field(default=None)
    last_n: int = Field(default=0)
    last_hash: str = Field(default='')


class ResolvedDocuments(BaseModel):
    """ResolvedDocuments"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    documents: list[ResolvedDocument]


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


class RunSavedQuery(BaseModel):
    """A run of a saved query: parameters of its own, over the defaults."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    parameters: dict[str, Any] = Field(default_factory=dict)
    semantic_query: str = Field(default='')
    max_rows: int | None = Field(default=None)
    timeout: float | None = Field(default=None)
    every_project: bool = Field(default=False)


class SaveDraft(BaseModel):
    """Write the edit in progress."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    content: str
    base_n: int = Field(default=0)


class SavedQueries(BaseModel):
    """SavedQueries"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    queries: list[SavedQueryView]


class SavedQuery(BaseModel):
    """A query to keep on a project, by name: its Cypher, what it is for, and its parameters' defaults."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    description: str = Field(default='')
    cypher: str
    parameters: dict[str, Any] = Field(default_factory=dict)
    if_version: int = Field(default=0)


class SavedQueryAnswers(BaseModel):
    """Each saved query's answer, in the order asked; a query refused or failed says why in its own `error`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    answers: list[CypherAnswer]


class SavedQueryBatch(BaseModel):
    """Several saved queries answered as one, from one reading of what the caller may see."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    queries: list[BatchedSavedQuery]
    semantic_query: str = Field(default='')
    max_rows: int | None = Field(default=None)
    timeout: float | None = Field(default=None)
    every_project: bool = Field(default=False)


class SavedQuerySavers(BaseModel):
    """Who may save a project's queries besides creator and admin: identities (group:<id>, user id, app:<id>)."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    saver_ids: list[Ref] = Field(default_factory=list)


class SavedQueryView(BaseModel):
    """SavedQueryView"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    project_id: str
    name: str
    description: str
    cypher: str
    parameters: dict[str, Any]
    version: int
    updated_by: str
    updated_at: datetime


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
    audience: list[Subject] = Field(default_factory=list)
    project_id: Ref
    approval_policy: ApprovalPolicyInput | None = Field(default=None)
    type: str | None = Field(default=None)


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


class SqlAnswer(BaseModel):
    """What a statement returned, or why it did not run."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    columns: list[str] = Field(default_factory=list)
    rows: list[list[Any]] = Field(default_factory=list)
    truncated: bool = Field(default=False)
    error: str = Field(default='')


class SqlAnswers(BaseModel):
    """Each statement's answer, in the order asked; one refused or failed says why in its own `error`."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    answers: list[SqlAnswer]


class SqlBatch(BaseModel):
    """Several statements answered as one read, in one transaction: a page's tables."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    queries: list[BatchedSql]
    project_id: Ref | None = Field(default=None)
    max_rows: int | None = Field(default=None)
    timeout: float | None = Field(default=None)


class SqlQuery(BaseModel):
    """A read-only query, its parameters, and where it reads."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    sql: str
    parameters: dict[str, Any] = Field(default_factory=dict)
    project_id: Ref | None = Field(default=None)
    timeout: float | None = Field(default=None)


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


class StateDefinition(BaseModel):
    """One state a document of the type can be in."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str | None = Field(default=None)
    name: str
    label: str = Field(default='')
    initial: bool = Field(default=False)
    final: bool = Field(default=False)
    closed: bool = Field(default=False)


class StateView(BaseModel):
    """Where a typed document stands among its type's states."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    label: str = Field(default='')
    final: bool = Field(default=False)


class StorageReplicas(BaseModel):
    """StorageReplicas"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    replicas: list[ReplicaShown]


class StoredCarryRule(BaseModel):
    """A carrying rule as a project keeps it: by the permanent ids of its types and fields."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    grants: str = Field(default='read')
    to_type_id: str
    field_ids: list[str]
    via: list[str]
    hops: int = Field(default=1)
    from_type_ids: list[str] = Field(default_factory=list)
    when: ConditionOutput | None = Field(default=None)


class SubscriberView(BaseModel):
    """An organisation holding a library: the release it holds, and why the last copy failed, if it did."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    org_id: str
    release_n: int
    error: str = Field(default='')
    copied_at: datetime | None = Field(default=None)


class TransferOwner(BaseModel):
    """Who the document should belong to next."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    user_id: Ref


class TransitionDefinition(BaseModel):
    """A move from one state to another: who may make it, and what it needs."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str | None = Field(default=None)
    from_state: str
    to_state: str
    label: str = Field(default='')
    by: list[Subject] = Field(default_factory=list)
    reason: Literal['optional', 'required'] = Field(default='optional')
    requires_approval: bool = Field(default=False)


class TypeChange(BaseModel):
    """One definition of a type, kept: who changed it to this, and when."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    version: int
    definition: TypeDefinitionOutput
    changed_by: str
    changed_at: datetime


class TypeDefinitionInput(BaseModel):
    """What a type is: its name, its fields, and the states its documents move through."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    label: str = Field(default='')
    description: str = Field(default='')
    fields: list[FieldDefinitionInput] = Field(default_factory=list)
    field_groups: list[FieldGroup] = Field(default_factory=list)
    states: list[StateDefinition] = Field(default_factory=list)
    transitions: list[TransitionDefinition] = Field(default_factory=list)
    access: list[AccessRuleInput] = Field(default_factory=list)
    actions: list[str] = Field(default_factory=list)
    owner_follows_rules: bool = Field(default=False)
    deleted_fields: list[DeletedFieldInput] = Field(default_factory=list)


class TypeDefinitionOutput(BaseModel):
    """What a type is: its name, its fields, and the states its documents move through."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    name: str
    label: str = Field(default='')
    description: str = Field(default='')
    fields: list[FieldDefinitionOutput] = Field(default_factory=list)
    field_groups: list[FieldGroup] = Field(default_factory=list)
    states: list[StateDefinition] = Field(default_factory=list)
    transitions: list[TransitionDefinition] = Field(default_factory=list)
    access: list[AccessRuleOutput] = Field(default_factory=list)
    actions: list[str] = Field(default_factory=list)
    owner_follows_rules: bool = Field(default=False)
    deleted_fields: list[DeletedFieldOutput] = Field(default_factory=list)


class TypeHistory(BaseModel):
    """TypeHistory"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    changes: list[TypeChange] = Field(default_factory=list)


class TypeList(BaseModel):
    """TypeList"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    types: list[DocumentType] = Field(default_factory=list)


class TypeRefusal(BaseModel):
    """TypeRefusal"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    detail: str
    blocked: list[Blocked] = Field(default_factory=list)


class TypedFields(BaseModel):
    """A document's type and its fields' values, at its head; `type` is None for a note."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: DocumentType | None = Field(default=None)
    fields: list[FieldValue] = Field(default_factory=list)
    missing: list[str] = Field(default_factory=list)
    state: StateView | None = Field(default=None)
    moves: list[MoveView] = Field(default_factory=list)


class UndeletedDocuments(BaseModel):
    """Each document undeleted on its own: those done, and those refused."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    undeleted: list[str] = Field(default_factory=list)
    refused: list[NotUndeleted] = Field(default_factory=list)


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
    parent_id: Ref | None = Field(default=None)
    to_top: bool = Field(default=False)
    archived: bool | None = Field(default=None)


class UpdateFrame(BaseModel):
    """One relayed change or caret position."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    type: Literal['edit', 'cursor']
    update: str | None = Field(default=None)


class Upstream(BaseModel):
    """One version above the document, how it is reached, and its state."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    document_id: str
    doc_id: str = Field(default='')
    slug: str = Field(default='')
    title: str = Field(default='')
    visible: bool = Field(default=True)
    n: int
    state: DecisionState
    via: str
    path: list[list[Any]] = Field(default_factory=list)
    depth: int = Field(default=0)
    through_doc_id: str = Field(default='')
    through_title: str = Field(default='')
    through_visible: bool = Field(default=True)
    gating: bool
    moved: bool = Field(default=False)
    superseded: bool = Field(default=False)
    behind_moved: bool = Field(default=False)


class ValidationError(BaseModel):
    """ValidationError"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    loc: list[str | int]
    msg: str
    type: str
    input: Any | None = Field(default=None)
    ctx: dict[str, Any] = Field(default_factory=dict)


class VersionDecision(BaseModel):
    """One version's decision state, and who stands behind it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    n: int
    state: DecisionState
    approved_by: list[str] = Field(default_factory=list)
    withdrawn_by: list[str] = Field(default_factory=list)
    rejected_by: str = Field(default='')
    valid_until: datetime | None = Field(default=None)


class VersionFileRow(BaseModel):
    """A file a version carries."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    size: int
    content_type: str
    sha256: str
    checked: str = Field(default='')
    removed_at: datetime | None = Field(default=None)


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
    acting_for: str | None = Field(default=None)
    created_at: datetime | None = Field(default=None)
    files: list[VersionFileRow] = Field(default_factory=list)


class WatchChange(BaseModel):
    """What changes; the rest stays."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    if_version: int
    name: str | None = Field(default=None)
    condition: ConditionInput | None = Field(default=None)
    fires: WatchFires | None = Field(default=None)
    fields: list[str] | None = Field(default=None)
    due: list[DueMoment] | None = Field(default=None)
    skip_actor: bool | None = Field(default=None)
    notify: list[Subject] | None = Field(default=None)


class WatchEventView(BaseModel):
    """One event: ids only."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    seq: int
    at: datetime
    watch_id: str
    event: str
    document_id: str
    slug: str
    n: int | None
    moment: FiredMoment | None = Field(default=None)
    decision: DecisionMark | None = Field(default=None)


class WatchEventsView(BaseModel):
    """The events after your cursor that tell you, oldest first."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    events: list[WatchEventView]
    next: int


class WatchSettingsChange(BaseModel):
    """WatchSettingsChange"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    retention_days: int


class WatchSettingsView(BaseModel):
    """The organisation's settings for its watches."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    retention_days: int


class WatchView(BaseModel):
    """A watch as its owner reads it."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    id: str
    name: str
    project_id: str | None
    type_id: str | None
    document_ids: list[str]
    condition: ConditionOutput | None
    fires: str
    fields: list[str] = Field(default_factory=list)
    due: list[DueMoment] = Field(default_factory=list)
    skip_actor: bool = Field(default=False)
    notify: list[str]
    state: str
    version: int
    created_at: datetime
    webhook: WebhookView | None = Field(default=None)


class WatchesView(BaseModel):
    """WatchesView"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    watches: list[WatchView]


class WebhookSecret(BaseModel):
    """The webhook as set, and its signing secret: shown this once."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    webhook: WebhookView
    secret: str


class WebhookSet(BaseModel):
    """Where to send a watch's events."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    url: str


class WebhookView(BaseModel):
    """A watch's webhook, and how its sending goes."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    url: str
    state: str
    delivered_seq: int
    delivered_at: datetime | None
    failing_since: datetime | None
    last_error: str


class WhoHasAccess(BaseModel):
    """WhoHasAccess"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    identity: str
    name: str
    can: str
    why: list[str] = Field(default_factory=list)


class Within(BaseModel):
    """True of a document that relates by `relation` to `document`, directly or through others."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    relation: str
    document: str


class WriterGrant(BaseModel):
    """WriterGrant"""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    writers: list[Subject] = Field(default_factory=list)


class YourDecisions(BaseModel):
    """What the reader may do on the head version, so a page offers only that."""

    model_config = ConfigDict(extra='allow', populate_by_name=True)
    approver: bool = Field(default=False)
    wrote_head: bool = Field(default=False)
    may_approve: bool = Field(default=False)
    may_reject: bool = Field(default=False)
    may_withdraw: bool = Field(default=False)
    may_set_policy: bool = Field(default=False)


AccessAsk.model_rebuild()
AccessAsks.model_rebuild()
AccessLogEntry.model_rebuild()
AccessRuleInput.model_rebuild()
AccessRuleOutput.model_rebuild()
AddMember.model_rebuild()
AncestorBreak.model_rebuild()
AppendAccepted.model_rebuild()
AppendVersion.model_rebuild()
ApprovalPolicyInput.model_rebuild()
ApprovalPolicyOutput.model_rebuild()
ApprovalStageInput.model_rebuild()
ApprovalStageOutput.model_rebuild()
Approver.model_rebuild()
AskForAccess.model_rebuild()
AtLeast.model_rebuild()
Basis.model_rebuild()
BatchedQuery.model_rebuild()
BatchedSavedQuery.model_rebuild()
BatchedSql.model_rebuild()
Below.model_rebuild()
BiAppGrantView.model_rebuild()
BiAppGrants.model_rebuild()
BiBrokenView.model_rebuild()
BiColumnName.model_rebuild()
BiCondition.model_rebuild()
BiConfigChange.model_rebuild()
BiConfigInput.model_rebuild()
BiConfigOutput.model_rebuild()
BiConfigView.model_rebuild()
BiLimitsInput.model_rebuild()
BiLimitsOutput.model_rebuild()
BiLogin.model_rebuild()
BiLoginChange.model_rebuild()
BiLoginCreate.model_rebuild()
BiLoginEventView.model_rebuild()
BiLoginHistory.model_rebuild()
BiLoginList.model_rebuild()
BiLoginView.model_rebuild()
BiRelationColumn.model_rebuild()
BiStatus.model_rebuild()
BiTypeConfigInput.model_rebuild()
BiTypeConfigOutput.model_rebuild()
BiTypeLimit.model_rebuild()
BiView.model_rebuild()
BiViewChange.model_rebuild()
BindFolder.model_rebuild()
Blocked.model_rebuild()
BlockedBy.model_rebuild()
BulkAccess.model_rebuild()
BulkAccessDone.model_rebuild()
BulkDelete.model_rebuild()
BulkDeleted.model_rebuild()
BulkDocument.model_rebuild()
BulkDocumentAccess.model_rebuild()
BulkDocumentDone.model_rebuild()
BulkDocuments.model_rebuild()
BulkDocumentsDone.model_rebuild()
BulkMove.model_rebuild()
BulkMoveDone.model_rebuild()
BulkMoves.model_rebuild()
BulkMovesDone.model_rebuild()
BulkRefused.model_rebuild()
BulkVersion.model_rebuild()
BulkVersionDone.model_rebuild()
BulkVersions.model_rebuild()
BulkVersionsDone.model_rebuild()
CarryRuleInput.model_rebuild()
CarryRuleOutput.model_rebuild()
Carrying.model_rebuild()
CarryingView.model_rebuild()
ChainBreak.model_rebuild()
ChainReport.model_rebuild()
ChangeType.model_rebuild()
ChoiceDetailInput.model_rebuild()
ChoiceDetailOutput.model_rebuild()
CitedPassage.model_rebuild()
CitedSource.model_rebuild()
Colleague.model_rebuild()
Colleagues.model_rebuild()
CommentList.model_rebuild()
CommentRow.model_rebuild()
ConditionInput.model_rebuild()
ConditionOutput.model_rebuild()
CreateFolder.model_rebuild()
CreateProject.model_rebuild()
CurrentApprovalStage.model_rebuild()
CypherAnswer.model_rebuild()
DecideEdge.model_rebuild()
DecisionEntry.model_rebuild()
DecisionMark.model_rebuild()
DecisionReason.model_rebuild()
DefinedType.model_rebuild()
DeletedDocument.model_rebuild()
DeletedDocuments.model_rebuild()
DeletedFieldInput.model_rebuild()
DeletedFieldOutput.model_rebuild()
DeletedSlugs.model_rebuild()
DocumentAccessLog.model_rebuild()
DocumentAccessView.model_rebuild()
DocumentDecisions.model_rebuild()
DocumentPerson.model_rebuild()
DocumentRoster.model_rebuild()
DocumentTree.model_rebuild()
DocumentType.model_rebuild()
DraftFrame.model_rebuild()
DraftPublished.model_rebuild()
DraftState.model_rebuild()
DueDecision.model_rebuild()
DueDecisions.model_rebuild()
DueMoment.model_rebuild()
EdgeEvidence.model_rebuild()
EdgeReview.model_rebuild()
ErasedDocuments.model_rebuild()
ExportAsked.model_rebuild()
ExportPage.model_rebuild()
ExportStarted.model_rebuild()
ExportedVersion.model_rebuild()
FieldDefinitionInput.model_rebuild()
FieldDefinitionOutput.model_rebuild()
FieldGroup.model_rebuild()
FieldLibrary.model_rebuild()
FieldValue.model_rebuild()
FileLink.model_rebuild()
FileList.model_rebuild()
FileRow.model_rebuild()
FileStoreShown.model_rebuild()
FileStoreStatus.model_rebuild()
FiredMoment.model_rebuild()
Folder.model_rebuild()
FolderProject.model_rebuild()
FolderRow.model_rebuild()
GrantView.model_rebuild()
GraphConnection.model_rebuild()
GraphCypherAnswers.model_rebuild()
GraphCypherBatch.model_rebuild()
GraphCypherQuery.model_rebuild()
GraphShown.model_rebuild()
Group.model_rebuild()
GroupChange.model_rebuild()
GroupHistory.model_rebuild()
GroupList.model_rebuild()
GroupName.model_rebuild()
GroupRefusal.model_rebuild()
HTTPValidationError.model_rebuild()
HelloFrame.model_rebuild()
HoldEvent.model_rebuild()
HoldHistory.model_rebuild()
HoldReleased.model_rebuild()
HoldView.model_rebuild()
Impact.model_rebuild()
KnownFileRow.model_rebuild()
KnownFiles.model_rebuild()
LedgerBreak.model_rebuild()
LedgerReport.model_rebuild()
Libraries.model_rebuild()
LibraryField.model_rebuild()
LibraryFieldChange.model_rebuild()
LibraryView.model_rebuild()
Lineage.model_rebuild()
LineageEdge.model_rebuild()
LockedDocument.model_rebuild()
MayAnswer.model_rebuild()
MayAsked.model_rebuild()
MentionCandidate.model_rebuild()
MentionOptions.model_rebuild()
MetadataSchema.model_rebuild()
Move.model_rebuild()
MoveView.model_rebuild()
MovedSource.model_rebuild()
MyParagraph.model_rebuild()
Named.model_rebuild()
NamedApprover.model_rebuild()
NewFile.model_rebuild()
NewFileStore.model_rebuild()
NewLibrary.model_rebuild()
NewRelease.model_rebuild()
NewReplica.model_rebuild()
NewWatch.model_rebuild()
NotUndeleted.model_rebuild()
OccupantView.model_rebuild()
OfferedLibrary.model_rebuild()
OrganisationApp.model_rebuild()
OrganisationApps.model_rebuild()
OrganisationStorage.model_rebuild()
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
PublishedLibrary.model_rebuild()
PurgeAnswer.model_rebuild()
PurgeBlock.model_rebuild()
PurgedDocument.model_rebuild()
Readiness.model_rebuild()
Reasons.model_rebuild()
Recipient.model_rebuild()
Recipients.model_rebuild()
RelationDecision.model_rebuild()
RelationDeclaration.model_rebuild()
RelationEdge.model_rebuild()
RelationEdges.model_rebuild()
RelationRow.model_rebuild()
RelationType.model_rebuild()
RelationVocabulary.model_rebuild()
ReleaseView.model_rebuild()
Repin.model_rebuild()
ReplicaShown.model_rebuild()
ResolveComment.model_rebuild()
ResolveDocuments.model_rebuild()
ResolvedDocument.model_rebuild()
ResolvedDocuments.model_rebuild()
RoomMessage.model_rebuild()
RosterFrame.model_rebuild()
RunSavedQuery.model_rebuild()
SaveDraft.model_rebuild()
SavedQueries.model_rebuild()
SavedQuery.model_rebuild()
SavedQueryAnswers.model_rebuild()
SavedQueryBatch.model_rebuild()
SavedQuerySavers.model_rebuild()
SavedQueryView.model_rebuild()
SearchHit.model_rebuild()
SearchResults.model_rebuild()
SettleAsk.model_rebuild()
SharedDocumentList.model_rebuild()
SharedDocumentPublish.model_rebuild()
SharedDocumentPublished.model_rebuild()
SharedDocumentSummary.model_rebuild()
SnapshotRequest.model_rebuild()
SqlAnswer.model_rebuild()
SqlAnswers.model_rebuild()
SqlBatch.model_rebuild()
SqlQuery.model_rebuild()
StaleNode.model_rebuild()
StaleQueue.model_rebuild()
StaleRow.model_rebuild()
StaleTree.model_rebuild()
StateDefinition.model_rebuild()
StateView.model_rebuild()
StorageReplicas.model_rebuild()
StoredCarryRule.model_rebuild()
SubscriberView.model_rebuild()
TransferOwner.model_rebuild()
TransitionDefinition.model_rebuild()
TypeChange.model_rebuild()
TypeDefinitionInput.model_rebuild()
TypeDefinitionOutput.model_rebuild()
TypeHistory.model_rebuild()
TypeList.model_rebuild()
TypeRefusal.model_rebuild()
TypedFields.model_rebuild()
UndeletedDocuments.model_rebuild()
UnverifiedAncestor.model_rebuild()
UpdateFolder.model_rebuild()
UpdateFrame.model_rebuild()
Upstream.model_rebuild()
ValidationError.model_rebuild()
VersionDecision.model_rebuild()
VersionFileRow.model_rebuild()
VersionList.model_rebuild()
VersionRow.model_rebuild()
WatchChange.model_rebuild()
WatchEventView.model_rebuild()
WatchEventsView.model_rebuild()
WatchSettingsChange.model_rebuild()
WatchSettingsView.model_rebuild()
WatchView.model_rebuild()
WatchesView.model_rebuild()
WebhookSecret.model_rebuild()
WebhookSet.model_rebuild()
WebhookView.model_rebuild()
WhoHasAccess.model_rebuild()
Within.model_rebuild()
WriterGrant.model_rebuild()
YourDecisions.model_rebuild()
