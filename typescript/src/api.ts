/**
 * Every operation of the client API, one method each.
 *
 * GENERATED from openapi.json by tools/codegen.py; do not edit.
 */

import type {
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
  BiStatus,
  BiView,
  BiViewChange,
  BindFolder,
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
  ResolveDocuments,
  ResolvedDocuments,
  RunSavedQuery,
  SaveDraft,
  SavedQueries,
  SavedQuery,
  SavedQueryAnswers,
  SavedQueryBatch,
  SavedQuerySavers,
  SavedQueryView,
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
  TypeHistory,
  TypeList,
  TypedFields,
  UndeletedDocuments,
  UpdateFolder,
  VersionList,
  VersionRow,
  WatchChange,
  WatchEventsView,
  WatchSettingsChange,
  WatchSettingsView,
  WatchView,
  WatchesView,
  WebhookSecret,
  WebhookSet,
  WriterGrant,
} from "./models.js";
import { idOf, resolve, slugOf, subjectOf } from "./refs.js";
import type { Lines } from "./lines.js";
import type { Ref, Slug, Subject, Shape } from "./refs.js";

/** The request shapes whose fields may name things, and how (`refs.resolve`). */
const SHAPES: Record<string, Shape> = {
  "?create_folder": { project_id: "ref" },
  "?decisions_due": { project_id: "ref" },
  "?deleted": { type_id: "ref", project_id: "ref" },
  "?search": { project_id: "ref" },
  "?tree": { project_id: "ref" },
  "AccessRuleInput": { who: "subject" },
  "AddMember": { member: "subject" },
  "AppendVersion": { relations: { shape: "RelationDeclaration" } },
  "ApprovalPolicyInput": { approvers: { shape: "Approver" }, stages: { shape: "ApprovalStageInput" } },
  "ApprovalStageInput": { approvers: { shape: "Approver" } },
  "Approver": { id: "ref" },
  "BiColumnName": { field_id: "ref" },
  "BiConfigChange": { config: { shape: "BiConfigInput" } },
  "BiConfigInput": { types: { shape: "BiTypeConfigInput" } },
  "BiLimitsInput": { types: { shape: "BiTypeLimit" } },
  "BiLoginCreate": { limits: { shape: "BiLimitsInput" } },
  "BiTypeConfigInput": { type_id: "ref", column_names: { shape: "BiColumnName" } },
  "BiTypeLimit": { type_id: "ref" },
  "BindFolder": { project_id: "ref" },
  "BulkAccess": { documents: { shape: "BulkDocumentAccess" } },
  "BulkDelete": { slugs: "slug" },
  "BulkDocument": { audience: "subject", writers: "subject", relations: { shape: "RelationDeclaration" } },
  "BulkDocumentAccess": { slug: "slug", readers: "subject", writers: "subject" },
  "BulkDocuments": { documents: { shape: "BulkDocument" } },
  "BulkMove": { slug: "slug" },
  "BulkMoves": { moves: { shape: "BulkMove" } },
  "BulkVersion": { slug: "slug", relations: { shape: "RelationDeclaration" } },
  "BulkVersions": { versions: { shape: "BulkVersion" } },
  "ChangeType": { definition: { shape: "TypeDefinitionInput" } },
  "CreateFolder": { parent_id: "ref", folder_id: "ref" },
  "DecisionReason": { device_key_id: "ref" },
  "DeletedFieldInput": { field: { shape: "FieldDefinitionInput" } },
  "DeletedSlugs": { slugs: "slug" },
  "ExportAsked": { project_id: "ref" },
  "FieldDefinitionInput": { columns: { shape: "FieldDefinitionInput" }, writers: "subject" },
  "GraphCypherBatch": { project_id: "ref" },
  "GraphCypherQuery": { project_id: "ref" },
  "LibraryFieldChange": { definition: { shape: "FieldDefinitionInput" } },
  "NewWatch": { project_id: "ref", type_id: "ref", document_ids: "ref", notify: "subject" },
  "PlaceDocument": { parent_id: "ref" },
  "PostComment": { parent_id: "ref" },
  "RelationDeclaration": { target: "slug" },
  "SavedQuerySavers": { saver_ids: "ref" },
  "SharedDocumentPublish": { audience: "subject", project_id: "ref", approval_policy: { shape: "ApprovalPolicyInput" } },
  "SqlBatch": { project_id: "ref" },
  "SqlQuery": { project_id: "ref" },
  "TransferOwner": { user_id: "ref" },
  "TransitionDefinition": { by: "subject" },
  "TypeDefinitionInput": { fields: { shape: "FieldDefinitionInput" }, transitions: { shape: "TransitionDefinition" }, access: { shape: "AccessRuleInput" }, deleted_fields: { shape: "DeletedFieldInput" } },
  "UpdateFolder": { parent_id: "ref" },
  "WatchChange": { notify: "subject" },
  "WriterGrant": { writers: "subject" },
};

/** How the client sends one call; the transport it is built with provides it. */
export type Call = <T>(
  method: string,
  path: string,
  options: { query?: Record<string, unknown>; body?: unknown; kind?: "json" | "text" | "none" | "lines"; timed?: boolean },
) => Promise<T>;

/** `chain`: A document's chain: its versions, sources, holds, drafts and staleness. */
export class ChainApi {
  constructor(protected readonly call: Call) {}

  /** Who gained or lost access through a rule, a field or a relation, newest first. */
  accessLog(slug: Slug): Promise<DocumentAccessLog> {
    return this.call<DocumentAccessLog>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/access-log`, {});
  }

  /** Append a version to a co-authored document */
  append(slug: Slug, body: AppendVersion): Promise<AppendAccepted> {
    return this.call<AppendAccepted>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/versions`, { body: resolve(SHAPES, "AppendVersion", body) });
  }

  /** Approve one version */
  approve(slug: Slug, n: number, body: DecisionReason): Promise<DocumentDecisions> {
    return this.call<DocumentDecisions>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/versions/${encodeURIComponent(String(n))}/approve`, { body: resolve(SHAPES, "DecisionReason", body) });
  }

  /** Every pending, rejected, withdrawn or expired version above this document */
  blockedBy(slug: Slug): Promise<BlockedBy> {
    return this.call<BlockedBy>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/blocked-by`, {});
  }

  /** This document needs no approval from its next undecided version on */
  clearApprovalPolicy(slug: Slug): Promise<DocumentDecisions> {
    return this.call<DocumentDecisions>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/approval-policy`, {});
  }

  /** A person saying yes or no to what the agent proposed. */
  decideSource(edgeId: Ref, body: DecideEdge): Promise<LineageEdge> {
    return this.call<LineageEdge>("POST", `/v1/docchain/shared/edges/${encodeURIComponent(String(idOf(edgeId, "edge_id")))}/decide`, { body });
  }

  /** A document's approval policy, each version's decision state, and every decision */
  decisions(slug: Slug): Promise<DocumentDecisions> {
    return this.call<DocumentDecisions>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/decisions`, {});
  }

  /** Mark a document deleted: out of every read, every version kept, until undeleted or purged. */
  delete(slug: Slug): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}`, { kind: "none" });
  }

  /** Documents marked deleted that the caller may undelete or purge, the latest first */
  deleted(query: { limit?: number; before?: string | null; type_id?: Ref; project_id?: Ref } = {}): Promise<DeletedDocuments> {
    return this.call<DeletedDocuments>("GET", `/v1/docchain/deleted`, { query: resolve(SHAPES, "?deleted", query) as Record<string, unknown> });
  }

  /** Throw the edit in progress away: its text was written as a version another way. */
  dropDraft(slug: Slug): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/draft`, { kind: "none" });
  }

  /** Chain Fields */
  fields(slug: Slug): Promise<TypedFields> {
    return this.call<TypedFields>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/fields`, {});
  }

  /** Still editing: hold what is built on this document */
  hold(slug: Slug, body: PlaceHold): Promise<HoldView> {
    return this.call<HoldView>("PUT", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/hold`, { body });
  }

  /** Every hold and release on this document */
  holds(slug: Slug): Promise<HoldHistory> {
    return this.call<HoldHistory>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/hold/history`, {});
  }

  /** Everything that requires this document or was built on it, however far down, with its state */
  impact(slug: Slug): Promise<Impact> {
    return this.call<Impact>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/impact`, {});
  }

  /** The verdict the person's own model gave, so reopening the row shows the same one. */
  keepSourceReview(edgeId: Ref, body: EdgeReview): Promise<EdgeReview> {
    return this.call<EdgeReview>("PUT", `/v1/docchain/shared/edges/${encodeURIComponent(String(idOf(edgeId, "edge_id")))}/review`, { body });
  }

  /** Both directions around one version, plus what it quoted. */
  lineage(slug: Slug, query: { n?: number } = {}): Promise<Lineage> {
    return this.call<Lineage>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/lineage`, { query });
  }

  /** Along one of its type's transitions, by whoever it names; recorded in the document's ledger. */
  move(slug: Slug, body: Move): Promise<TypedFields> {
    return this.call<TypedFields>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/transitions`, { body });
  }

  /** Read a published document, if you are allowed to. */
  page(slug: Slug): Promise<string> {
    return this.call<string>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}`, { kind: "text" });
  }

  /** The head version's passages, with the ids search would show for them. */
  passages(slug: Slug): Promise<Passages> {
    return this.call<Passages>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/passages`, {});
  }

  /** Turn the draft into a version. */
  publishDraft(slug: Slug): Promise<DraftPublished> {
    return this.call<DraftPublished>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/draft/publish`, {});
  }

  /** Refused (409) while anything blocks it, naming each; a dry run answers what would be purged, in order, or what blocks it, and removes nothing. */
  purge(slug: Slug, query: { with_dependents?: boolean; dry_run?: boolean } = {}): Promise<PurgeAnswer> {
    return this.call<PurgeAnswer>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/purge`, { query });
  }

  /** Refused (409) while anything blocks any of them, naming each; a dry run answers what would be purged, ends first, or what blocks it, and removes nothing. */
  purgeMany(body: DeletedSlugs, query: { with_dependents?: boolean; dry_run?: boolean } = {}): Promise<PurgeAnswer> {
    return this.call<PurgeAnswer>("POST", `/v1/docchain/deleted/purge`, { query, body: resolve(SHAPES, "DeletedSlugs", body) });
  }

  /** Pull a co-authored chain */
  read(slug: Slug, query: { after?: number } = {}): Promise<VersionList> {
    return this.call<VersionList>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/versions`, { query });
  }

  /** The unsaved edit in progress, if there is one. */
  readDraft(slug: Slug): Promise<DraftState> {
    return this.call<DraftState>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/draft`, {});
  }

  /** Whether this document is ready to act on, and why not */
  readiness(slug: Slug): Promise<Readiness> {
    return this.call<Readiness>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/readiness`, {});
  }

  /** Reject one version: final for that version */
  reject(slug: Slug, n: number, body: DecisionReason): Promise<DocumentDecisions> {
    return this.call<DocumentDecisions>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/versions/${encodeURIComponent(String(n))}/reject`, { body: resolve(SHAPES, "DecisionReason", body) });
  }

  /** Done editing: offer resolution of what is built on this document */
  release(slug: Slug): Promise<HoldReleased> {
    return this.call<HoldReleased>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/hold`, {});
  }

  /** "I have read the change and it is still true." The only thing that takes a document out of the stale queue, and deliberately not automatic when a source is appended to — that would assert somebody had checked when nobody had. */
  repinSource(edgeId: Ref, body: Repin): Promise<LineageEdge> {
    return this.call<LineageEdge>("POST", `/v1/docchain/shared/edges/${encodeURIComponent(String(idOf(edgeId, "edge_id")))}/repin`, { body });
  }

  /** Write the edit in progress. */
  saveDraft(slug: Slug, body: SaveDraft): Promise<void> {
    return this.call<void>("PUT", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/draft`, { body, kind: "none" });
  }

  /** Set who approves this document, and how many must agree */
  setApprovalPolicy(slug: Slug, body: ApprovalPolicyInput): Promise<DocumentDecisions> {
    return this.call<DocumentDecisions>("PUT", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/approval-policy`, { body: resolve(SHAPES, "ApprovalPolicyInput", body) });
  }

  /** Owner only, and a full replacement of the list. */
  setWriters(slug: Slug, body: WriterGrant): Promise<WriterGrant> {
    return this.call<WriterGrant>("PUT", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/writers`, { body: resolve(SHAPES, "WriterGrant", body) });
  }

  /** What this edge is believed *on*, rather than who believed it. */
  sourceEvidence(edgeId: Ref): Promise<EdgeEvidence> {
    return this.call<EdgeEvidence>("GET", `/v1/docchain/shared/edges/${encodeURIComponent(String(idOf(edgeId, "edge_id")))}/evidence`, {});
  }

  /** `null` when nobody has asked. */
  sourceReview(edgeId: Ref): Promise<EdgeReview | null> {
    return this.call<EdgeReview | null>("GET", `/v1/docchain/shared/edges/${encodeURIComponent(String(idOf(edgeId, "edge_id")))}/review`, {});
  }

  /** One person's work queue, furthest behind first. */
  stale(query: { limit?: number } = {}): Promise<StaleQueue> {
    return this.call<StaleQueue>("GET", `/v1/docchain/stale`, { query });
  }

  /** With `whole`, every tree joined to this document's: the chain a whole-tree run fixes, in one read. */
  staleness(slug: Slug, query: { whole?: boolean } = {}): Promise<StaleTree> {
    return this.call<StaleTree>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/staleness`, { query });
  }

  /** Publish a rendered document snapshot and get its shareable URL. */
  start(body: SharedDocumentPublish): Promise<SharedDocumentPublished> {
    return this.call<SharedDocumentPublished>("POST", `/v1/docchain/shared`, { body: resolve(SHAPES, "SharedDocumentPublish", body) });
  }

  /** Hand a document to somebody else in its organisation. */
  transfer(slug: Slug, body: TransferOwner): Promise<OwnerTransferred> {
    return this.call<OwnerTransferred>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/owner`, { body: resolve(SHAPES, "TransferOwner", body) });
  }

  /** Undelete a document: back as it was, every version and hash the same */
  undelete(slug: Slug): Promise<void> {
    return this.call<void>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/undelete`, { kind: "none" });
  }

  /** Undelete many documents, each on its own: those refused, and why */
  undeleteMany(body: DeletedSlugs): Promise<UndeletedDocuments> {
    return this.call<UndeletedDocuments>("POST", `/v1/docchain/deleted/undelete`, { body: resolve(SHAPES, "DeletedSlugs", body) });
  }

  /** Verify a document's version history against its hash chain */
  verify(slug: Slug): Promise<ChainReport> {
    return this.call<ChainReport>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/chain`, {});
  }

  /** One version's text, for whoever may open the document. */
  version(slug: Slug, n: number): Promise<VersionRow> {
    return this.call<VersionRow>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/versions/${encodeURIComponent(String(n))}`, {});
  }

  /** Everyone with access to the document by name, group, role, field, rule or relation, and why. */
  whoHasAccess(slug: Slug): Promise<DocumentAccessView> {
    return this.call<DocumentAccessView>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/who-has-access`, {});
  }

  /** Withdraw your approval of one version; it is withdrawn when withdrawals meet the rule */
  withdraw(slug: Slug, n: number, body: DecisionReason): Promise<DocumentDecisions> {
    return this.call<DocumentDecisions>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/versions/${encodeURIComponent(String(n))}/withdraw`, { body: resolve(SHAPES, "DecisionReason", body) });
  }
}

/** `graph`: The documents graph: Cypher, search, relations and paths. */
export class GraphApi {
  constructor(protected readonly call: Call) {}

  /** A project's carrying rules */
  carrying(projectId: Ref): Promise<CarryingView> {
    return this.call<CarryingView>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/carrying`, {});
  }

  /** Run your own read-only Cypher over the documents you may open, in one project or all of them */
  cypher(body: GraphCypherQuery): Promise<CypherAnswer> {
    return this.call<CypherAnswer>("POST", `/v1/docchain/graph/cypher`, { body: resolve(SHAPES, "GraphCypherQuery", body), timed: true });
  }

  /** Run your own read-only Cypher over the documents you may open, in one project or all of them */
  cypherStream(body: GraphCypherQuery): Lines {
    return this.call<never>("POST", `/v1/docchain/graph/cypher`, { body: resolve(SHAPES, "GraphCypherQuery", body), kind: "lines", timed: true }) as unknown as Lines;
  }

  /** What a dashboard asks: each query as `graph_cypher` would answer it, but what the caller may see is worked out once for all of them, in one transaction. */
  cypherMany(body: GraphCypherBatch): Promise<GraphCypherAnswers> {
    return this.call<GraphCypherAnswers>("POST", `/v1/docchain/graph/cypher/many`, { body: resolve(SHAPES, "GraphCypherBatch", body), timed: true });
  }

  /** By whoever may write its source document; outside the version's hash, as a derivation edge's judgement is. */
  decideRelation(relationId: Ref, body: RelationDecision): Promise<RelationRow> {
    return this.call<RelationRow>("POST", `/v1/docchain/relations/${encodeURIComponent(String(idOf(relationId, "relation_id")))}/decision`, { body });
  }

  /** Of `documents` (slugs), the ones the caller may take `action` on: readable, and a rule of their type granting `action:<action>` names them, its condition holding now. */
  may(body: MayAsked): Promise<MayAnswer> {
    return this.call<MayAnswer>("POST", `/v1/docchain/may`, { body });
  }

  /** The chain of fewest relations between two documents (weighed routes: Cypher over RELATES) */
  path(query: { from: string; to: string; type?: Array<string> }): Promise<RelationEdges> {
    return this.call<RelationEdges>("GET", `/v1/docchain/relations/path`, { query });
  }

  /** What each document's current version was built on: the project's graph without one read per document. */
  projectLinks(projectId: Ref): Promise<ProjectLinks> {
    return this.call<ProjectLinks>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/links`, {});
  }

  /** What each document's head declares, proposed ones included: the project's graph without one read per document. */
  projectRelations(projectId: Ref): Promise<ProjectRelations> {
    return this.call<ProjectRelations>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/relations`, {});
  }

  /** A project's saved queries */
  queries(projectId: Ref): Promise<SavedQueries> {
    return this.call<SavedQueries>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/queries`, {});
  }

  /** A page of your export: each document as its pinned version holds it */
  readExport(exportId: Ref, query: { after?: number; limit?: number; content?: boolean } = {}): Promise<ExportPage> {
    return this.call<ExportPage>("GET", `/v1/docchain/exports/${encodeURIComponent(String(idOf(exportId, "export_id")))}`, { query });
  }

  /** A document's typed relations, walked by type and depth */
  relations(slug: Slug, query: { type?: Array<string>; depth?: number; direction?: string; include_candidates?: boolean } = {}): Promise<RelationEdges> {
    return this.call<RelationEdges>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/relations`, { query });
  }

  /** Remove a project's saved query */
  removeQuery(projectId: Ref, name: string): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/queries/${encodeURIComponent(String(name))}`, { kind: "none" });
  }

  /** Each query as `run_query` would answer it, but what the caller may see is worked out once for all of them, in one transaction. */
  runQueries(projectId: Ref, body: SavedQueryBatch): Promise<SavedQueryAnswers> {
    return this.call<SavedQueryAnswers>("POST", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/queries/run-many`, { body, timed: true });
  }

  /** Run a project's saved query over what you may open */
  runQuery(projectId: Ref, name: string, body: RunSavedQuery): Promise<CypherAnswer> {
    return this.call<CypherAnswer>("POST", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/queries/${encodeURIComponent(String(name))}/run`, { body, timed: true });
  }

  /** Read-only Cypher whose every `$parameter` is declared with a default; checked now, as it will run. */
  saveQuery(projectId: Ref, name: string, body: SavedQuery): Promise<SavedQueryView> {
    return this.call<SavedQueryView>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/queries/${encodeURIComponent(String(name))}`, { body });
  }

  /** Find passages by meaning across the documents you can open. */
  search(query: { q: string; limit?: number; project_id: Ref; meta?: Array<string> }): Promise<SearchResults> {
    return this.call<SearchResults>("GET", `/v1/docchain/shared/search`, { query: resolve(SHAPES, "?search", query) as Record<string, unknown> });
  }

  /** By the project's creator or an organisation's admin: who, named in which fields of a type, reads or writes what reaches such a document along which relations, in at most how many hops. */
  setCarrying(projectId: Ref, body: Carrying): Promise<CarryingView> {
    return this.call<CarryingView>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/carrying`, { body });
  }

  /** By the project's creator or an organisation's admin: the types bind everybody who files in it. */
  setRelationTypes(projectId: Ref, body: RelationVocabulary): Promise<ProjectRow> {
    return this.call<ProjectRow>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/relation-types`, { body });
  }

  /** Documents closest in meaning to this one, among those you can open. */
  similar(slug: Slug, query: { limit?: number } = {}): Promise<SearchResults> {
    return this.call<SearchResults>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/similar`, { query });
  }

  /** Decided once: what you may see now, each document at its head version now. */
  startExport(body: ExportAsked): Promise<ExportStarted> {
    return this.call<ExportStarted>("POST", `/v1/docchain/exports`, { body: resolve(SHAPES, "ExportAsked", body) });
  }
}

/** `sql`: Raw read-only SQL over the organisation's tables, as only what the caller may read. */
export class SqlApi {
  constructor(protected readonly call: Call) {}

  /** Run your own read-only SQL over the documents you may open, answered as it streams */
  query(body: SqlQuery): Lines {
    return this.call<never>("POST", `/v1/docchain/sql`, { body: resolve(SHAPES, "SqlQuery", body), kind: "lines", timed: true }) as unknown as Lines;
  }

  /** What a page asks: each statement as `sql_query` would answer it, whole, but read in one transaction with one connection and one lease. */
  queryMany(body: SqlBatch): Promise<SqlAnswers> {
    return this.call<SqlAnswers>("POST", `/v1/docchain/sql/many`, { body: resolve(SHAPES, "SqlBatch", body), timed: true });
  }
}

/** `watches`: Watches: conditions over documents, and the events that tell whom they name. */
export class WatchesApi {
  constructor(protected readonly call: Call) {}

  /** It fires from now on: the documents that already meet it are recorded, not announced. */
  create(body: NewWatch): Promise<WatchView> {
    return this.call<WatchView>("POST", `/v1/docchain/watches`, { body: resolve(SHAPES, "NewWatch", body) });
  }

  /** Remove a watch */
  delete(watchId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}`, { kind: "none" });
  }

  /** The events after your cursor that name you — you, a group you are in now, your role, or anyone with access — on a document you may read now; oldest first. */
  events(query: { after?: number; limit?: number } = {}): Promise<WatchEventsView> {
    return this.call<WatchEventsView>("GET", `/v1/docchain/watches/events`, { query });
  }

  /** One of your watches */
  get(watchId: Ref): Promise<WatchView> {
    return this.call<WatchView>("GET", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}`, {});
  }

  /** Your watches */
  list(): Promise<WatchesView> {
    return this.call<WatchesView>("GET", `/v1/docchain/watches`, {});
  }

  /** Stop a watch firing */
  pause(watchId: Ref): Promise<WatchView> {
    return this.call<WatchView>("POST", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}/pause`, {});
  }

  /** For an event whose webhook said `recipients_more`: the people it tells now, in user id order. */
  recipients(watchId: Ref, seq: number, query: { after?: string; limit?: number } = {}): Promise<Recipients> {
    return this.call<Recipients>("GET", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}/events/${encodeURIComponent(String(seq))}/recipients`, { query });
  }

  /** Stop sending a watch's events to a URL */
  removeWebhook(watchId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}/webhook`, { kind: "none" });
  }

  /** It fires from now on: what changed while it was paused is recorded, not announced. */
  resume(watchId: Ref): Promise<WatchView> {
    return this.call<WatchView>("POST", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}/resume`, {});
  }

  /** An organisation admin's to set. */
  setSettings(body: WatchSettingsChange): Promise<WatchSettingsView> {
    return this.call<WatchSettingsView>("PUT", `/v1/docchain/watches/settings`, { body });
  }

  /** Signed batches of its events, sent after the writes that made them, retried until taken. */
  setWebhook(watchId: Ref, body: WebhookSet): Promise<WebhookSecret> {
    return this.call<WebhookSecret>("PUT", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}/webhook`, { body });
  }

  /** The organisation's settings for watches */
  settings(): Promise<WatchSettingsView> {
    return this.call<WatchSettingsView>("GET", `/v1/docchain/watches/settings`, {});
  }

  /** A changed condition fires from now on, as a new watch does: what meets it is recorded, not announced. */
  update(watchId: Ref, body: WatchChange): Promise<WatchView> {
    return this.call<WatchView>("PATCH", `/v1/docchain/watches/${encodeURIComponent(String(idOf(watchId, "watch_id")))}`, { body: resolve(SHAPES, "WatchChange", body) });
  }
}

/** `files`: A document's files, and the organisation's own store they are kept in. */
export class FilesApi {
  constructor(protected readonly call: Call) {}

  /** For whoever may write the document. */
  announce(slug: Slug, body: NewFile): Promise<FileRow> {
    return this.call<FileRow>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/files`, { body });
  }

  /** Tried with a small file first: a store that does not take, give back and delete it is not kept. */
  connectStore(body: NewFileStore): Promise<FileStoreStatus> {
    return this.call<FileStoreStatus>("PUT", `/v1/docchain/file-store`, { body });
  }

  /** Disconnect the store, as an organisation admin; refused while it holds files */
  disconnectStore(): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/file-store`, { kind: "none" });
  }

  /** The organisation's files, for its admin: whoever added them, or whomever they are about */
  known(query: { added_by?: string; about?: string; after?: string; limit?: number } = {}): Promise<KnownFiles> {
    return this.call<KnownFiles>("GET", `/v1/docchain/file-store/files`, { query });
  }

  /** For whoever may read the document. */
  link(slug: Slug, fileId: Ref): Promise<FileLink> {
    return this.call<FileLink>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/files/${encodeURIComponent(String(idOf(fileId, "file_id")))}/link`, {});
  }

  /** A document's files: its current version's, and those of earlier ones */
  list(slug: Slug): Promise<FileList> {
    return this.call<FileList>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/files`, {});
  }

  /** Remove a file's content for good, as an organisation admin; the versions that carry it stay */
  remove(slug: Slug, fileId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/files/${encodeURIComponent(String(idOf(fileId, "file_id")))}`, { kind: "none" });
  }

  /** Whether files can be added; for an organisation admin, where they go */
  store(): Promise<FileStoreStatus> {
    return this.call<FileStoreStatus>("GET", `/v1/docchain/file-store`, {});
  }
}

/** `bi`: The BI export: how current it is, and what it holds (an admin's). */
export class BiApi {
  constructor(protected readonly call: Call) {}

  /** The apps that may manage BI logins */
  apps(): Promise<BiAppGrants> {
    return this.call<BiAppGrants>("GET", `/v1/docchain/bi/apps`, {});
  }

  /** A BI login's connection limit and statement timeout */
  changeLogin(name: string, body: BiLoginChange): Promise<BiLoginView> {
    return this.call<BiLoginView>("PATCH", `/v1/docchain/bi/logins/${encodeURIComponent(String(name))}`, { body });
  }

  /** The BI export's configuration */
  config(): Promise<BiConfigView> {
    return this.call<BiConfigView>("GET", `/v1/docchain/bi/config`, {});
  }

  /** Make a BI login: what it may read and its load limits; its password shown this once */
  createLogin(body: BiLoginCreate): Promise<BiLoginView> {
    return this.call<BiLoginView>("POST", `/v1/docchain/bi/logins`, { body: resolve(SHAPES, "BiLoginCreate", body) });
  }

  /** Delete a BI view */
  deleteView(name: string): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/bi/views/${encodeURIComponent(String(name))}`, { kind: "none" });
  }

  /** Switch off the BI export for this organisation */
  disable(): Promise<BiStatus> {
    return this.call<BiStatus>("POST", `/v1/docchain/bi/disable`, {});
  }

  /** Disable a BI login: its open sessions end, no other login is touched */
  disableLogin(name: string): Promise<BiLoginView> {
    return this.call<BiLoginView>("POST", `/v1/docchain/bi/logins/${encodeURIComponent(String(name))}/disable`, {});
  }

  /** Switch on the BI export for this organisation: its login, with the password shown this once */
  enable(): Promise<BiLogin> {
    return this.call<BiLogin>("POST", `/v1/docchain/bi/enable`, {});
  }

  /** Enable a disabled BI login again, with its password as it was */
  enableLogin(name: string): Promise<BiLoginView> {
    return this.call<BiLoginView>("POST", `/v1/docchain/bi/logins/${encodeURIComponent(String(name))}/enable`, {});
  }

  /** Let an app manage BI logins: those it makes, in this organisation */
  grantApp(appId: Ref): Promise<BiAppGrants> {
    return this.call<BiAppGrants>("PUT", `/v1/docchain/bi/apps/${encodeURIComponent(String(idOf(appId, "app_id")))}`, {});
  }

  /** One BI login */
  login(name: string): Promise<BiLoginView> {
    return this.call<BiLoginView>("GET", `/v1/docchain/bi/logins/${encodeURIComponent(String(name))}`, {});
  }

  /** Every change to the organisation's BI logins and the apps that manage them, newest first */
  loginHistory(): Promise<BiLoginHistory> {
    return this.call<BiLoginHistory>("GET", `/v1/docchain/bi/history`, {});
  }

  /** An org admin's: every one. */
  logins(): Promise<BiLoginList> {
    return this.call<BiLoginList>("GET", `/v1/docchain/bi/logins`, {});
  }

  /** A new password for the BI export's login, shown this once; the old one stops working */
  newPassword(): Promise<BiLogin> {
    return this.call<BiLogin>("POST", `/v1/docchain/bi/password`, {});
  }

  /** Checked by making it over the bi tables as they stand (422 when it does not work or reads outside bi, 409 while the export is off or not built yet); in bi within moments, and made again at every build. */
  putView(name: string, body: BiViewChange): Promise<BiView> {
    return this.call<BiView>("PUT", `/v1/docchain/bi/views/${encodeURIComponent(String(name))}`, { body });
  }

  /** Remove a BI login: its open sessions end and its role is dropped */
  removeLogin(name: string): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/bi/logins/${encodeURIComponent(String(name))}`, { kind: "none" });
  }

  /** Stop an app managing BI logins; the logins it made stay, for an org admin to manage */
  revokeApp(appId: Ref): Promise<BiAppGrants> {
    return this.call<BiAppGrants>("DELETE", `/v1/docchain/bi/apps/${encodeURIComponent(String(idOf(appId, "app_id")))}`, {});
  }

  /** Fields left out, relation columns, pinned column names; the tables are made again within moments. */
  setConfig(body: BiConfigChange): Promise<BiConfigView> {
    return this.call<BiConfigView>("PUT", `/v1/docchain/bi/config`, { body: resolve(SHAPES, "BiConfigChange", body) });
  }

  /** What a BI login may read: the types listed, and per type the field values; at its next query */
  setLoginLimits(name: string, body: BiLimitsInput): Promise<BiLoginView> {
    return this.call<BiLoginView>("PUT", `/v1/docchain/bi/logins/${encodeURIComponent(String(name))}/limits`, { body: resolve(SHAPES, "BiLimitsInput", body) });
  }

  /** The BI export: on, where, how current */
  status(): Promise<BiStatus> {
    return this.call<BiStatus>("GET", `/v1/docchain/bi`, {});
  }

  /** The organisation's BI views */
  views(): Promise<Array<BiView>> {
    return this.call<Array<BiView>>("GET", `/v1/docchain/bi/views`, {});
  }
}

/** `storage`: An organisation's graph and its replicas (an igni super admin's). */
export class StorageApi {
  constructor(protected readonly call: Call) {}

  /** Add a replica: filled from Postgres while the others serve, then read like them */
  addReplica(orgId: Ref, body: NewReplica): Promise<StorageReplicas> {
    return this.call<StorageReplicas>("POST", `/v1/docchain/storage/${encodeURIComponent(String(idOf(orgId, "org_id")))}/replicas`, { body });
  }

  /** An organisation's graph, if it has one */
  organisation(orgId: Ref): Promise<OrganisationStorage> {
    return this.call<OrganisationStorage>("GET", `/v1/docchain/storage/${encodeURIComponent(String(idOf(orgId, "org_id")))}`, {});
  }

  /** Forget an organisation's graph, switching DocChain off for it; the graph itself is untouched */
  remove(orgId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/storage/${encodeURIComponent(String(idOf(orgId, "org_id")))}`, { kind: "none" });
  }

  /** Stop using a replica; its graph is left as it is */
  removeReplica(orgId: Ref, replicaId: Ref): Promise<StorageReplicas> {
    return this.call<StorageReplicas>("DELETE", `/v1/docchain/storage/${encodeURIComponent(String(idOf(orgId, "org_id")))}/replicas/${encodeURIComponent(String(idOf(replicaId, "replica_id")))}`, {});
  }

  /** An organisation's graph replicas and their states */
  replicas(orgId: Ref): Promise<StorageReplicas> {
    return this.call<StorageReplicas>("GET", `/v1/docchain/storage/${encodeURIComponent(String(idOf(orgId, "org_id")))}/replicas`, {});
  }

  /** Connects and checks it is Neo4j 5 or later first: a graph that does not answer is never kept. */
  set(orgId: Ref, body: GraphConnection): Promise<OrganisationStorage> {
    return this.call<OrganisationStorage>("PUT", `/v1/docchain/storage/${encodeURIComponent(String(idOf(orgId, "org_id")))}`, { body });
  }
}

/** Every operation of the client API. */
export class DocChainApi {
  readonly chain: ChainApi;
  readonly graph: GraphApi;
  readonly sql: SqlApi;
  readonly watches: WatchesApi;
  readonly files: FilesApi;
  readonly bi: BiApi;
  readonly storage: StorageApi;

  constructor(protected readonly call: Call) {
    this.chain = new ChainApi(call);
    this.graph = new GraphApi(call);
    this.sql = new SqlApi(call);
    this.watches = new WatchesApi(call);
    this.files = new FilesApi(call);
    this.bi = new BiApi(call);
    this.storage = new StorageApi(call);
  }

  /** A read-only project of your organisation's, holding a copy of each release from now on. */
  acceptLibrary(libraryId: Ref): Promise<OfferedLibrary> {
    return this.call<OfferedLibrary>("POST", `/v1/docchain/libraries/${encodeURIComponent(String(idOf(libraryId, "library_id")))}/accept`, {});
  }

  /** Add Group Member */
  addGroupMember(groupId: Ref, body: AddMember): Promise<Group> {
    return this.call<Group>("POST", `/v1/docchain/groups/${encodeURIComponent(String(idOf(groupId, "group_id")))}/members`, { body: resolve(SHAPES, "AddMember", body) });
  }

  /** Ask to be let into a document — for yourself or a colleague. */
  askForAccess(slug: Slug, body: AskForAccess): Promise<LockedDocument> {
    return this.call<LockedDocument>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/access`, { body });
  }

  /** Join this folder to a project */
  bindFolder(body: BindFolder): Promise<FolderProject> {
    return this.call<FolderProject>("PUT", `/v1/docchain/projects/folders`, { body: resolve(SHAPES, "BindFolder", body) });
  }

  /** Up to 1,000 documents, as one change. */
  bulkAccess(body: BulkAccess, query: { keep_going?: boolean; dry_run?: boolean } = {}): Promise<BulkAccessDone> {
    return this.call<BulkAccessDone>("PUT", `/v1/docchain/bulk/access`, { query, body: resolve(SHAPES, "BulkAccess", body) });
  }

  /** Up to 1,000 of the caller's documents, as one change. */
  bulkDelete(body: BulkDelete, query: { keep_going?: boolean; dry_run?: boolean } = {}): Promise<BulkDeleted> {
    return this.call<BulkDeleted>("POST", `/v1/docchain/bulk/delete`, { query, body: resolve(SHAPES, "BulkDelete", body) });
  }

  /** Up to 1,000 documents into one project, as one change. */
  bulkDocuments(projectId: Ref, body: BulkDocuments, query: { keep_going?: boolean; dry_run?: boolean } = {}): Promise<BulkDocumentsDone> {
    return this.call<BulkDocumentsDone>("POST", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/bulk/documents`, { query, body: resolve(SHAPES, "BulkDocuments", body) });
  }

  /** Up to 1,000 documents, as one change: each moved as a single move would be, by whoever its transition names, recorded in its ledger. */
  bulkMoves(body: BulkMoves, query: { keep_going?: boolean; dry_run?: boolean } = {}): Promise<BulkMovesDone> {
    return this.call<BulkMovesDone>("POST", `/v1/docchain/bulk/moves`, { query, body: resolve(SHAPES, "BulkMoves", body) });
  }

  /** Up to 1,000 versions, as one change: each as a single write would be, against its own `base_n`. */
  bulkVersions(body: BulkVersions, query: { keep_going?: boolean; dry_run?: boolean } = {}): Promise<BulkVersionsDone> {
    return this.call<BulkVersionsDone>("POST", `/v1/docchain/bulk/versions`, { query, body: resolve(SHAPES, "BulkVersions", body) });
  }

  /** Add, rename, change or remove fields. */
  changeType(typeId: Ref, body: ChangeType): Promise<DocumentType> {
    return this.call<DocumentType>("PUT", `/v1/docchain/types/${encodeURIComponent(String(idOf(typeId, "type_id")))}`, { body: resolve(SHAPES, "ChangeType", body) });
  }

  /** People this account could share something with. */
  colleagues(query: { q?: string } = {}): Promise<Colleagues> {
    return this.call<Colleagues>("GET", `/v1/colleagues`, { query });
  }

  /** Make a folder, at top level or inside a folder or document. */
  createFolder(body: CreateFolder, query: { project_id?: Ref } = {}): Promise<FolderRow> {
    return this.call<FolderRow>("POST", `/v1/docchain/shared/folders`, { query: resolve(SHAPES, "?create_folder", query) as Record<string, unknown>, body: resolve(SHAPES, "CreateFolder", body) });
  }

  /** Create Group */
  createGroup(projectId: Ref, body: GroupName): Promise<Group> {
    return this.call<Group>("POST", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/groups`, { body });
  }

  /** A group of the whole organisation (a role, say): an organisation admin's to make and manage. */
  createOrgGroup(body: GroupName): Promise<Group> {
    return this.call<Group>("POST", `/v1/docchain/groups`, { body });
  }

  /** 409 with the existing project when the name is taken, case aside: the caller offers to join it. */
  createProject(body: CreateProject): Promise<ProjectRow> {
    return this.call<ProjectRow>("POST", `/v1/docchain/projects`, { body });
  }

  /** Create Type */
  createType(projectId: Ref, body: TypeDefinitionInput): Promise<DocumentType> {
    return this.call<DocumentType>("POST", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/types`, { body: resolve(SHAPES, "TypeDefinitionInput", body) });
  }

  /** What awaits a decision, and approvals that expire, across the documents you may open */
  decisionsDue(query: { before?: string | null; project_id?: Ref; approver?: string } = {}): Promise<DueDecisions> {
    return this.call<DueDecisions>("GET", `/v1/docchain/decisions/due`, { query: resolve(SHAPES, "?decisions_due", query) as Record<string, unknown> });
  }

  /** Safe to send every time (from code that defines its types, say). */
  defineType(projectId: Ref, name: string, body: TypeDefinitionInput): Promise<DefinedType> {
    return this.call<DefinedType>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/types/${encodeURIComponent(String(name))}`, { body: resolve(SHAPES, "TypeDefinitionInput", body) });
  }

  /** Remove a folder. */
  deleteFolder(folderId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/shared/folders/${encodeURIComponent(String(idOf(folderId, "folder_id")))}`, { kind: "none" });
  }

  /** Refused while a document of the project or one of its types still names it. */
  deleteGroup(groupId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/groups/${encodeURIComponent(String(idOf(groupId, "group_id")))}`, { kind: "none" });
  }

  /** Delete Type */
  deleteType(typeId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/types/${encodeURIComponent(String(idOf(typeId, "type_id")))}`, { kind: "none" });
  }

  /** Who this document is shared with. */
  documentRoster(slug: Slug): Promise<DocumentRoster> {
    return this.call<DocumentRoster>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/people`, {});
  }

  /** Their ids resolve as unknown from then on. */
  eraseRemovedDocuments(body: ResolveDocuments): Promise<ErasedDocuments> {
    return this.call<ErasedDocuments>("POST", `/v1/docchain/documents/erase`, { body });
  }

  /** Fields defined once for the project, each with the types using it. */
  fieldLibrary(projectId: Ref): Promise<FieldLibrary> {
    return this.call<FieldLibrary>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/fields`, {});
  }

  /** The organisation's projects, by name */
  findProjects(query: { q?: string; limit?: number } = {}): Promise<ProjectList> {
    return this.call<ProjectList>("GET", `/v1/docchain/projects`, { query });
  }

  /** Let one more person read this document. */
  grantView(slug: Slug, body: GrantView): Promise<void> {
    return this.call<void>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/audience`, { body, kind: "none" });
  }

  /** Group History */
  groupHistory(groupId: Ref): Promise<GroupHistory> {
    return this.call<GroupHistory>("GET", `/v1/docchain/groups/${encodeURIComponent(String(idOf(groupId, "group_id")))}/history`, {});
  }

  /** The libraries it publishes, and those offered to it. */
  libraries(): Promise<Libraries> {
    return this.call<Libraries>("GET", `/v1/docchain/libraries`, {});
  }

  /** Read the comments on a shared document */
  listComments(slug: Slug, query: { include_resolved?: boolean } = {}): Promise<CommentList> {
    return this.call<CommentList>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/comments`, { query });
  }

  /** List the documents you have published. */
  listDocuments(query: { offset?: number; limit?: number } = {}): Promise<SharedDocumentList> {
    return this.call<SharedDocumentList>("GET", `/v1/docchain/shared`, { query });
  }

  /** List Groups */
  listGroups(projectId: Ref): Promise<GroupList> {
    return this.call<GroupList>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/groups`, {});
  }

  /** The organisation's own groups, named in any of its projects. */
  listOrgGroups(): Promise<GroupList> {
    return this.call<GroupList>("GET", `/v1/docchain/groups`, {});
  }

  /** List Types */
  listTypes(projectId: Ref): Promise<TypeList> {
    return this.call<TypeList>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/types`, {});
  }

  /** An app that may define the project's types keeps it: from then on only that app changes its types, their access rules, its relation types, metadata keys and carrying rules; an organisation admin no longer does. */
  lockProject(projectId: Ref): Promise<ProjectRow> {
    return this.call<ProjectRow>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/lock`, {});
  }

  /** What a document is, for somebody who cannot read it. */
  lockedDocument(slug: Slug): Promise<LockedDocument> {
    return this.call<LockedDocument>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/access`, {});
  }

  /** People a comment on this document could name. */
  mentionOptions(slug: Slug, query: { q?: string } = {}): Promise<MentionOptions> {
    return this.call<MentionOptions>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/mentions`, { query });
  }

  /** Offer a library to another organisation */
  offerLibrary(libraryId: Ref, orgId: Ref): Promise<void> {
    return this.call<void>("PUT", `/v1/docchain/libraries/${encodeURIComponent(String(idOf(libraryId, "library_id")))}/offers/${encodeURIComponent(String(idOf(orgId, "org_id")))}`, { kind: "none" });
  }

  /** The organisation's apps a document could be shared with. */
  organisationApps(): Promise<OrganisationApps> {
    return this.call<OrganisationApps>("GET", `/v1/apps`, {});
  }

  /** File a document under a folder or another document, or put it away. */
  placeDocument(slug: Slug, body: PlaceDocument): Promise<void> {
    return this.call<void>("PATCH", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/place`, { body: resolve(SHAPES, "PlaceDocument", body), kind: "none" });
  }

  /** Comment on a version of a shared document */
  postComment(slug: Slug, body: PostComment): Promise<CommentRow> {
    return this.call<CommentRow>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/comments`, { body: resolve(SHAPES, "PostComment", body) });
  }

  /** By title, a page at a time: follow `next` until it is empty. */
  projectDocuments(projectId: Ref, query: { name?: string; ref?: string; meta?: Array<string>; limit?: number; after?: string } = {}): Promise<ProjectDocuments> {
    return this.call<ProjectDocuments>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/documents`, { query });
  }

  /** A project's header */
  projectStatus(projectId: Ref): Promise<ProjectStatus> {
    return this.call<ProjectStatus>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/status`, {});
  }

  /** Make a project a library others may be offered */
  publishLibrary(projectId: Ref, body: NewLibrary): Promise<LibraryView> {
    return this.call<LibraryView>("POST", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/library`, { body });
  }

  /** Read Group */
  readGroup(groupId: Ref): Promise<Group> {
    return this.call<Group>("GET", `/v1/docchain/groups/${encodeURIComponent(String(idOf(groupId, "group_id")))}`, {});
  }

  /** One project */
  readProject(projectId: Ref): Promise<ProjectRow> {
    return this.call<ProjectRow>("GET", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}`, {});
  }

  /** Read Type */
  readType(typeId: Ref): Promise<DocumentType> {
    return this.call<DocumentType>("GET", `/v1/docchain/types/${encodeURIComponent(String(idOf(typeId, "type_id")))}`, {});
  }

  /** Every document of its project at its head version; copied into each organisation that accepted it. */
  releaseLibrary(libraryId: Ref, body: NewRelease): Promise<ReleaseView> {
    return this.call<ReleaseView>("POST", `/v1/docchain/libraries/${encodeURIComponent(String(idOf(libraryId, "library_id")))}/releases`, { body });
  }

  /** They lose what the group gave them at once: groups are read on every request. */
  removeGroupMember(groupId: Ref, member: Subject): Promise<Group> {
    return this.call<Group>("DELETE", `/v1/docchain/groups/${encodeURIComponent(String(idOf(groupId, "group_id")))}/members/${encodeURIComponent(String(subjectOf(member)))}`, {});
  }

  /** Remove a field from the project's library, once no type uses it */
  removeLibraryField(projectId: Ref, name: string): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/fields/${encodeURIComponent(String(name))}`, { kind: "none" });
  }

  /** Rename Group */
  renameGroup(groupId: Ref, body: GroupName): Promise<Group> {
    return this.call<Group>("PUT", `/v1/docchain/groups/${encodeURIComponent(String(idOf(groupId, "group_id")))}`, { body });
  }

  /** Keyed on the comment, not on the document's slug. */
  replyToComment(commentId: Ref, body: PostReply): Promise<CommentRow> {
    return this.call<CommentRow>("POST", `/v1/docchain/comments/${encodeURIComponent(String(idOf(commentId, "comment_id")))}/replies`, { body });
  }

  /** Owner only — adjudicating a comment is the owner's call. */
  resolveComment(commentId: Ref, body: ResolveComment): Promise<CommentRow> {
    return this.call<CommentRow>("PATCH", `/v1/docchain/comments/${encodeURIComponent(String(idOf(commentId, "comment_id")))}`, { body });
  }

  /** A deleted document tells only that it was, when, and its last version's hash: never its title or text. */
  resolveDocuments(body: ResolveDocuments): Promise<ResolvedDocuments> {
    return this.call<ResolvedDocuments>("POST", `/v1/docchain/documents/resolve`, { body });
  }

  /** `bound`, `joined` (its remote is bound to exactly one project, so it is now too), `choose` or `unbound`. */
  resolveFolder(body: Folder): Promise<FolderProject> {
    return this.call<FolderProject>("POST", `/v1/docchain/projects/folders/resolve`, { body });
  }

  /** Refused as a whole, naming the documents, when a type using it has documents whose values it would not keep. */
  saveLibraryField(projectId: Ref, name: string, body: LibraryFieldChange): Promise<LibraryField> {
    return this.call<LibraryField>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/fields/${encodeURIComponent(String(name))}`, { body: resolve(SHAPES, "LibraryFieldChange", body) });
  }

  /** By the project's creator or an organisation's admin: the keys bind everybody who files in it. */
  setMetadataSchema(projectId: Ref, body: MetadataSchema): Promise<ProjectRow> {
    return this.call<ProjectRow>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/metadata-schema`, { body });
  }

  /** By the project's creator or an organisation's admin: who else may save queries; empty = only them. */
  setSavedQuerySavers(projectId: Ref, body: SavedQuerySavers): Promise<ProjectRow> {
    return this.call<ProjectRow>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/saved-query-savers`, { body: resolve(SHAPES, "SavedQuerySavers", body) });
  }

  /** Let them in, or do not. */
  settleAsk(slug: Slug, requestId: Ref, body: SettleAsk): Promise<void> {
    return this.call<void>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/access-requests/${encodeURIComponent(String(idOf(requestId, "request_id")))}`, { body, kind: "none" });
  }

  /** The local client's pull, for projecting comments into its graph. */
  syncComments(query: { since?: string | null; limit?: number } = {}): Promise<CommentList> {
    return this.call<CommentList>("GET", `/v1/docchain/comments/sync`, { query });
  }

  /** The folders and documents you have, as one tree. */
  tree(query: { include_archived?: boolean; project_id?: Ref } = {}): Promise<DocumentTree> {
    return this.call<DocumentTree>("GET", `/v1/docchain/shared/tree`, { query: resolve(SHAPES, "?tree", query) as Record<string, unknown> });
  }

  /** Type History */
  typeHistory(typeId: Ref): Promise<TypeHistory> {
    return this.call<TypeHistory>("GET", `/v1/docchain/types/${encodeURIComponent(String(idOf(typeId, "type_id")))}/history`, {});
  }

  /** Leave the project this folder is in */
  unbindFolder(query: { machine_id: string; path: string }): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/projects/folders`, { query, kind: "none" });
  }

  /** Only the app keeping it lets it go; then its creator and organisation admins change it as before. */
  unlockProject(projectId: Ref): Promise<ProjectRow> {
    return this.call<ProjectRow>("DELETE", `/v1/docchain/projects/${encodeURIComponent(String(idOf(projectId, "project_id")))}/lock`, {});
  }

  /** Rename, move or archive a folder. */
  updateFolder(folderId: Ref, body: UpdateFolder): Promise<FolderRow> {
    return this.call<FolderRow>("PATCH", `/v1/docchain/shared/folders/${encodeURIComponent(String(idOf(folderId, "folder_id")))}`, { body: resolve(SHAPES, "UpdateFolder", body) });
  }

  /** Who is waiting to be let into this document. */
  waitingOn(slug: Slug): Promise<AccessAsks> {
    return this.call<AccessAsks>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slugOf(slug)))}/access-requests`, {});
  }

  /** Stop offering a library to an organisation; what it holds stays */
  withdrawLibrary(libraryId: Ref, orgId: Ref): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/libraries/${encodeURIComponent(String(idOf(libraryId, "library_id")))}/offers/${encodeURIComponent(String(idOf(orgId, "org_id")))}`, { kind: "none" });
  }
}
