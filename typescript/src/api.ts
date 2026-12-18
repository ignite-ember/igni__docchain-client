/**
 * Every operation of the client API, one method each.
 *
 * GENERATED from openapi.json by tools/codegen.py; do not edit.
 */

import type {
  AccessAsks,
  AppendAccepted,
  AppendVersion,
  AskForAccess,
  BindFolder,
  ChainReport,
  Colleagues,
  CommentList,
  CommentRow,
  CreateFolder,
  CreateProject,
  CypherAnswer,
  DecideEdge,
  DocumentRoster,
  DocumentTree,
  DraftPublished,
  DraftState,
  EdgeEvidence,
  EdgeReview,
  Folder,
  FolderProject,
  FolderRow,
  GrantView,
  GraphCypherQuery,
  HoldHistory,
  HoldReleased,
  HoldView,
  Lineage,
  LineageEdge,
  LockedDocument,
  MentionOptions,
  MetadataSchema,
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
  UpdateFolder,
  VersionList,
  VersionRow,
  WriterGrant,
} from "./models.js";

/** How the client sends one call; the transport it is built with provides it. */
export type Call = <T>(
  method: string,
  path: string,
  options: { query?: Record<string, unknown>; body?: unknown; kind?: "json" | "text" | "none" },
) => Promise<T>;

/** `chain`: A document's chain: its versions, sources, holds, drafts and staleness. */
export class ChainApi {
  constructor(protected readonly call: Call) {}

  /** Append a version to a co-authored document */
  append(slug: string, body: AppendVersion): Promise<AppendAccepted> {
    return this.call<AppendAccepted>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/versions`, { body });
  }

  /** A person saying yes or no to what the agent proposed. */
  decideSource(edgeId: string, body: DecideEdge): Promise<LineageEdge> {
    return this.call<LineageEdge>("POST", `/v1/docchain/shared/edges/${encodeURIComponent(String(edgeId))}/decide`, { body });
  }

  /** Unpublish a shared document. */
  delete(slug: string): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slug))}`, { kind: "none" });
  }

  /** Throw the edit in progress away: its text was written as a version another way. */
  dropDraft(slug: string): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/draft`, { kind: "none" });
  }

  /** Still editing: hold what is built on this document */
  hold(slug: string, body: PlaceHold): Promise<HoldView> {
    return this.call<HoldView>("PUT", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/hold`, { body });
  }

  /** Every hold and release on this document */
  holds(slug: string): Promise<HoldHistory> {
    return this.call<HoldHistory>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/hold/history`, {});
  }

  /** The verdict the person's own model gave, so reopening the row shows the same one. */
  keepSourceReview(edgeId: string, body: EdgeReview): Promise<EdgeReview> {
    return this.call<EdgeReview>("PUT", `/v1/docchain/shared/edges/${encodeURIComponent(String(edgeId))}/review`, { body });
  }

  /** Both directions around one version, plus what it quoted. */
  lineage(slug: string, query: { n?: number } = {}): Promise<Lineage> {
    return this.call<Lineage>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/lineage`, { query });
  }

  /** Read a published document, if you are allowed to. */
  page(slug: string): Promise<string> {
    return this.call<string>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}`, { kind: "text" });
  }

  /** The head version's passages, with the ids search would show for them. */
  passages(slug: string): Promise<Passages> {
    return this.call<Passages>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/passages`, {});
  }

  /** Turn the draft into a version. */
  publishDraft(slug: string): Promise<DraftPublished> {
    return this.call<DraftPublished>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/draft/publish`, {});
  }

  /** Pull a co-authored chain */
  read(slug: string, query: { after?: number } = {}): Promise<VersionList> {
    return this.call<VersionList>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/versions`, { query });
  }

  /** The unsaved edit in progress, if there is one. */
  readDraft(slug: string): Promise<DraftState> {
    return this.call<DraftState>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/draft`, {});
  }

  /** Done editing: offer resolution of what is built on this document */
  release(slug: string): Promise<HoldReleased> {
    return this.call<HoldReleased>("DELETE", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/hold`, {});
  }

  /** "I have read the change and it is still true." The only thing that takes a document out of the stale queue, and deliberately not automatic when a source is appended to — that would assert somebody had checked when nobody had. */
  repinSource(edgeId: string, body: Repin): Promise<LineageEdge> {
    return this.call<LineageEdge>("POST", `/v1/docchain/shared/edges/${encodeURIComponent(String(edgeId))}/repin`, { body });
  }

  /** Write the edit in progress. */
  saveDraft(slug: string, body: SaveDraft): Promise<void> {
    return this.call<void>("PUT", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/draft`, { body, kind: "none" });
  }

  /** Owner only, and a full replacement of the list. */
  setWriters(slug: string, body: WriterGrant): Promise<WriterGrant> {
    return this.call<WriterGrant>("PUT", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/writers`, { body });
  }

  /** What this edge is believed *on*, rather than who believed it. */
  sourceEvidence(edgeId: string): Promise<EdgeEvidence> {
    return this.call<EdgeEvidence>("GET", `/v1/docchain/shared/edges/${encodeURIComponent(String(edgeId))}/evidence`, {});
  }

  /** `null` when nobody has asked. */
  sourceReview(edgeId: string): Promise<EdgeReview | null> {
    return this.call<EdgeReview | null>("GET", `/v1/docchain/shared/edges/${encodeURIComponent(String(edgeId))}/review`, {});
  }

  /** One person's work queue, furthest behind first. */
  stale(query: { limit?: number } = {}): Promise<StaleQueue> {
    return this.call<StaleQueue>("GET", `/v1/docchain/stale`, { query });
  }

  /** With `whole`, every tree joined to this document's: the chain a whole-tree run fixes, in one read. */
  staleness(slug: string, query: { whole?: boolean } = {}): Promise<StaleTree> {
    return this.call<StaleTree>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/staleness`, { query });
  }

  /** Publish a rendered document snapshot and get its shareable URL. */
  start(body: SharedDocumentPublish): Promise<SharedDocumentPublished> {
    return this.call<SharedDocumentPublished>("POST", `/v1/docchain/shared`, { body });
  }

  /** Hand a document to somebody else in its organisation. */
  transfer(slug: string, body: TransferOwner): Promise<OwnerTransferred> {
    return this.call<OwnerTransferred>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/owner`, { body });
  }

  /** Verify a document's version history against its hash chain */
  verify(slug: string): Promise<ChainReport> {
    return this.call<ChainReport>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/chain`, {});
  }

  /** One version's text, for whoever may open the document. */
  version(slug: string, n: number): Promise<VersionRow> {
    return this.call<VersionRow>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/versions/${encodeURIComponent(String(n))}`, {});
  }
}

/** `graph`: The documents graph: Cypher, search, relations and paths. */
export class GraphApi {
  constructor(protected readonly call: Call) {}

  /** Run your own read-only Cypher over the documents you may open, in one project or all of them */
  cypher(body: GraphCypherQuery): Promise<CypherAnswer> {
    return this.call<CypherAnswer>("POST", `/v1/docchain/graph/cypher`, { body });
  }

  /** By whoever may write its source document; outside the version's hash, as a derivation edge's judgement is. */
  decideRelation(relationId: string, body: RelationDecision): Promise<RelationRow> {
    return this.call<RelationRow>("POST", `/v1/docchain/relations/${encodeURIComponent(String(relationId))}/decision`, { body });
  }

  /** The chain of fewest relations between two documents (weighed routes: Cypher over RELATES) */
  path(query: { from: string; to: string; type?: Array<string> }): Promise<RelationEdges> {
    return this.call<RelationEdges>("GET", `/v1/docchain/relations/path`, { query });
  }

  /** What each document's current version was built on: the project's graph without one read per document. */
  projectLinks(projectId: string): Promise<ProjectLinks> {
    return this.call<ProjectLinks>("GET", `/v1/docchain/projects/${encodeURIComponent(String(projectId))}/links`, {});
  }

  /** What each document's head declares, proposed ones included: the project's graph without one read per document. */
  projectRelations(projectId: string): Promise<ProjectRelations> {
    return this.call<ProjectRelations>("GET", `/v1/docchain/projects/${encodeURIComponent(String(projectId))}/relations`, {});
  }

  /** A document's typed relations, walked by type and depth */
  relations(slug: string, query: { type?: Array<string>; depth?: number; direction?: string; include_candidates?: boolean } = {}): Promise<RelationEdges> {
    return this.call<RelationEdges>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/relations`, { query });
  }

  /** Find passages by meaning across the documents you can open. */
  search(query: { q: string; limit?: number; project_id: string; meta?: Array<string> }): Promise<SearchResults> {
    return this.call<SearchResults>("GET", `/v1/docchain/shared/search`, { query });
  }

  /** By the project's creator or an organisation's admin: the types bind everybody who files in it. */
  setRelationTypes(projectId: string, body: RelationVocabulary): Promise<ProjectRow> {
    return this.call<ProjectRow>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(projectId))}/relation-types`, { body });
  }

  /** Documents closest in meaning to this one, among those you can open. */
  similar(slug: string, query: { limit?: number } = {}): Promise<SearchResults> {
    return this.call<SearchResults>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/similar`, { query });
  }
}

/** Every operation of the client API. */
export class DocChainApi {
  readonly chain: ChainApi;
  readonly graph: GraphApi;

  constructor(protected readonly call: Call) {
    this.chain = new ChainApi(call);
    this.graph = new GraphApi(call);
  }

  /** Ask to be let into a document — for yourself or a colleague. */
  askForAccess(slug: string, body: AskForAccess): Promise<LockedDocument> {
    return this.call<LockedDocument>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/access`, { body });
  }

  /** Join this folder to a project */
  bindFolder(body: BindFolder): Promise<FolderProject> {
    return this.call<FolderProject>("PUT", `/v1/docchain/projects/folders`, { body });
  }

  /** People this account could share something with. */
  colleagues(query: { q?: string } = {}): Promise<Colleagues> {
    return this.call<Colleagues>("GET", `/v1/colleagues`, { query });
  }

  /** Make a folder, at top level or inside a folder or document. */
  createFolder(body: CreateFolder, query: { project_id?: string } = {}): Promise<FolderRow> {
    return this.call<FolderRow>("POST", `/v1/docchain/shared/folders`, { query, body });
  }

  /** 409 with the existing project when the name is taken, case aside: the caller offers to join it. */
  createProject(body: CreateProject): Promise<ProjectRow> {
    return this.call<ProjectRow>("POST", `/v1/docchain/projects`, { body });
  }

  /** Remove a folder. */
  deleteFolder(folderId: string): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/shared/folders/${encodeURIComponent(String(folderId))}`, { kind: "none" });
  }

  /** Who this document is shared with. */
  documentRoster(slug: string): Promise<DocumentRoster> {
    return this.call<DocumentRoster>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/people`, {});
  }

  /** The organisation's projects, by name */
  findProjects(query: { q?: string; limit?: number } = {}): Promise<ProjectList> {
    return this.call<ProjectList>("GET", `/v1/docchain/projects`, { query });
  }

  /** Let one more person read this document. */
  grantView(slug: string, body: GrantView): Promise<void> {
    return this.call<void>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/audience`, { body, kind: "none" });
  }

  /** Read the comments on a shared document */
  listComments(slug: string, query: { include_resolved?: boolean } = {}): Promise<CommentList> {
    return this.call<CommentList>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/comments`, { query });
  }

  /** List the documents you have published. */
  listDocuments(query: { offset?: number; limit?: number } = {}): Promise<SharedDocumentList> {
    return this.call<SharedDocumentList>("GET", `/v1/docchain/shared`, { query });
  }

  /** What a document is, for somebody who cannot read it. */
  lockedDocument(slug: string): Promise<LockedDocument> {
    return this.call<LockedDocument>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/access`, {});
  }

  /** People a comment on this document could name. */
  mentionOptions(slug: string, query: { q?: string } = {}): Promise<MentionOptions> {
    return this.call<MentionOptions>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/mentions`, { query });
  }

  /** The organisation's apps a document could be shared with. */
  organisationApps(): Promise<OrganisationApps> {
    return this.call<OrganisationApps>("GET", `/v1/apps`, {});
  }

  /** File a document under a folder or another document, or put it away. */
  placeDocument(slug: string, body: PlaceDocument): Promise<void> {
    return this.call<void>("PATCH", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/place`, { body, kind: "none" });
  }

  /** Comment on a version of a shared document */
  postComment(slug: string, body: PostComment): Promise<CommentRow> {
    return this.call<CommentRow>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/comments`, { body });
  }

  /** By title. */
  projectDocuments(projectId: string, query: { name?: string; ref?: string; meta?: Array<string> } = {}): Promise<ProjectDocuments> {
    return this.call<ProjectDocuments>("GET", `/v1/docchain/projects/${encodeURIComponent(String(projectId))}/documents`, { query });
  }

  /** A project's header */
  projectStatus(projectId: string): Promise<ProjectStatus> {
    return this.call<ProjectStatus>("GET", `/v1/docchain/projects/${encodeURIComponent(String(projectId))}/status`, {});
  }

  /** One project */
  readProject(projectId: string): Promise<ProjectRow> {
    return this.call<ProjectRow>("GET", `/v1/docchain/projects/${encodeURIComponent(String(projectId))}`, {});
  }

  /** Keyed on the comment, not on the document's slug. */
  replyToComment(commentId: string, body: PostReply): Promise<CommentRow> {
    return this.call<CommentRow>("POST", `/v1/docchain/comments/${encodeURIComponent(String(commentId))}/replies`, { body });
  }

  /** Owner only — adjudicating a comment is the owner's call. */
  resolveComment(commentId: string, body: ResolveComment): Promise<CommentRow> {
    return this.call<CommentRow>("PATCH", `/v1/docchain/comments/${encodeURIComponent(String(commentId))}`, { body });
  }

  /** `bound`, `joined` (its remote is bound to exactly one project, so it is now too), `choose` or `unbound`. */
  resolveFolder(body: Folder): Promise<FolderProject> {
    return this.call<FolderProject>("POST", `/v1/docchain/projects/folders/resolve`, { body });
  }

  /** By the project's creator or an organisation's admin: the keys bind everybody who files in it. */
  setMetadataSchema(projectId: string, body: MetadataSchema): Promise<ProjectRow> {
    return this.call<ProjectRow>("PUT", `/v1/docchain/projects/${encodeURIComponent(String(projectId))}/metadata-schema`, { body });
  }

  /** Let them in, or do not. */
  settleAsk(slug: string, requestId: string, body: SettleAsk): Promise<void> {
    return this.call<void>("POST", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/access-requests/${encodeURIComponent(String(requestId))}`, { body, kind: "none" });
  }

  /** The local client's pull, for projecting comments into its graph. */
  syncComments(query: { since?: string | null; limit?: number } = {}): Promise<CommentList> {
    return this.call<CommentList>("GET", `/v1/docchain/comments/sync`, { query });
  }

  /** The folders and documents you have, as one tree. */
  tree(query: { include_archived?: boolean; project_id?: string } = {}): Promise<DocumentTree> {
    return this.call<DocumentTree>("GET", `/v1/docchain/shared/tree`, { query });
  }

  /** Leave the project this folder is in */
  unbindFolder(query: { machine_id: string; path: string }): Promise<void> {
    return this.call<void>("DELETE", `/v1/docchain/projects/folders`, { query, kind: "none" });
  }

  /** Rename, move or archive a folder. */
  updateFolder(folderId: string, body: UpdateFolder): Promise<FolderRow> {
    return this.call<FolderRow>("PATCH", `/v1/docchain/shared/folders/${encodeURIComponent(String(folderId))}`, { body });
  }

  /** Who is waiting to be let into this document. */
  waitingOn(slug: string): Promise<AccessAsks> {
    return this.call<AccessAsks>("GET", `/v1/docchain/shared/${encodeURIComponent(String(slug))}/access-requests`, {});
  }
}
