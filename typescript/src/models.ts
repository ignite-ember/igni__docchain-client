/**
 * Every shape the client API sends or answers.
 *
 * GENERATED from openapi.json by tools/codegen.py; do not edit.
 */

/** One request, as the owner sees it. */
export interface AccessAsk {
  id: string;
  identity: string;
  name?: string;
  asked_by_name?: string;
  note?: string;
  status?: string;
  created_at: string;
}

/** The queue waiting on one document. */
export interface AccessAsks {
  asks?: Array<AccessAsk>;
}

/** A version whose own link holds, written from a version of another document that does not. */
export interface AncestorBreak {
  n: number;
  kind: string;
  detail: string;
  ancestor_id?: string;
  ancestor_slug?: string;
  ancestor_title?: string;
  ancestor_n?: number;
  ancestor_visible?: boolean;
  root_id?: string;
  root_slug?: string;
  root_title?: string;
  root_n?: number;
  root_kind?: string;
  root_visible?: boolean;
}

/** AppendAccepted */
export interface AppendAccepted {
  n: number;
  head_n: number;
}

/** One append to a co-authored chain. */
export interface AppendVersion {
  content: string;
  base_n: number;
  sources?: Record<string, unknown>;
  html?: string | null;
  metadata?: Record<string, unknown> | null;
  relations?: Array<RelationDeclaration> | null;
  citations?: Array<CitedSource>;
  session_id?: string | null;
}

/** A request to be let in — for yourself, or for a colleague. */
export interface AskForAccess {
  identity?: string;
  note?: string;
}

/** Join this folder to a project: after a choice, a search, or `/docchain project use <name>`. */
export interface BindFolder {
  machine_id: string;
  path: string;
  remote?: string | null;
  project_id: string;
}

/** The first place a chain does not hold, and what is wrong there. */
export interface ChainBreak {
  n: number;
  kind: string;
  detail: string;
}

/** One document's chain, walked. */
export interface ChainReport {
  doc_id: string;
  slug?: string;
  ok: boolean;
  versions: number;
  head_n?: number;
  head_hash?: string;
  broken?: ChainBreak | null;
  ancestry?: AncestorBreak | null;
  unverified?: Array<UnverifiedAncestor>;
}

/** One paragraph a write says it drew on. */
export interface CitedPassage {
  chunk_id: string;
  quote?: string;
  used_in?: Array<MyParagraph>;
}

/** Something outside the product that this version quoted. */
export interface CitedSource {
  url: string;
  kind?: string;
  title?: string;
  fetched_at?: string;
}

/** One person from the directory, with no document in the question. */
export interface Colleague {
  user_id: string;
  email: string;
  name: string;
}

/** Who this account could share something with. */
export interface Colleagues {
  people?: Array<Colleague>;
}

/** CommentList */
export interface CommentList {
  comments?: Array<CommentRow>;
  cursor?: string | null;
}

/** CommentRow */
export interface CommentRow {
  id: string;
  doc_id: string;
  version: number;
  thread_id: string;
  parent_id?: string | null;
  quote?: string;
  quote_start?: number | null;
  quote_end?: number | null;
  body: string;
  suggested_text?: string | null;
  status: string;
  resolved_in_n?: number | null;
  author_email?: string | null;
  created_at?: string | null;
  updated_at?: string | null;
}

/** A folder to make, and optionally the id it already has. */
export interface CreateFolder {
  name: string;
  parent_id?: string | null;
  folder_id?: string;
}

/** A name somebody typed. */
export interface CreateProject {
  name: string;
}

/** What a query returned, or why it did not run. */
export interface CypherAnswer {
  columns?: Array<string>;
  rows?: Array<Record<string, unknown>>;
  truncated?: boolean;
  error?: string;
}

/** DecideEdge */
export interface DecideEdge {
  state: string;
}

/** One named person on a document, and what they may do. */
export interface DocumentPerson {
  identity: string;
  user_id?: string;
  email?: string;
  name?: string;
  role?: string;
  is_app?: boolean;
}

/** Everyone who can open a document, as far as it can be said. */
export interface DocumentRoster {
  people?: Array<DocumentPerson>;
  reach?: string;
  domain?: string;
  can_manage?: boolean;
  url?: string;
}

/** The folders and the documents in one answer. */
export interface DocumentTree {
  folders?: Array<FolderRow>;
  documents?: Array<SharedDocumentSummary>;
}

/** The live draft, sent once on joining. */
export interface DraftFrame {
  type?: "draft";
  updates?: Array<string>;
  base_n?: number;
  crowded?: boolean;
}

/** The version a draft became. */
export interface DraftPublished {
  n?: number;
}

/** The edit in progress, as anybody who may read it sees it. */
export interface DraftState {
  exists?: boolean;
  content?: string;
  base_n?: number;
  head_n?: number;
  updated_by?: string;
}

/** Why an edge is believed, which is not the same as who said so. */
export interface EdgeEvidence {
  edge_id: string;
  source_slug: string;
  source_title: string;
  pinned_n: number;
  asserted_by?: string | null;
  passages?: Array<CitedPassage>;
}

/** An advisory verdict on a proposed source, and the two versions it was formed on. */
export interface EdgeReview {
  verdict: string;
  reason?: string;
  dependent_n: number;
  source_n: number;
}

/** One folder on one machine, as igni names it. */
export interface Folder {
  machine_id: string;
  path: string;
  remote?: string | null;
}

/** Which project the folder is: `bound`, `joined`, `choose` (see `candidates`) or `unbound`. */
export interface FolderProject {
  status: string;
  project?: ProjectRow | null;
  candidates?: Array<ProjectRow>;
}

/** One folder in somebody's filing. */
export interface FolderRow {
  id: string;
  name: string;
  parent_id?: string | null;
  archived?: boolean;
  updated_at?: string | null;
}

/** Let one more person read this document. */
export interface GrantView {
  identity: string;
}

/** A read-only query, its parameters, and where it reads. */
export interface GraphCypherQuery {
  cypher: string;
  parameters?: Record<string, unknown>;
  project_id?: string | null;
  semantic_query?: string;
  max_rows?: number;
}

/** HTTPValidationError */
export interface HTTPValidationError {
  detail?: Array<ValidationError>;
}

/** First frame out, so a client knows which occupant is itself. */
export interface HelloFrame {
  type?: "hello";
  you: OccupantView;
  heartbeat: number;
}

/** One hold placed or released. */
export interface HoldEvent {
  action: string;
  by_user_id: string;
  by_email?: string | null;
  holder_user_id: string;
  note?: string;
  at: string;
}

/** HoldHistory */
export interface HoldHistory {
  events?: Array<HoldEvent>;
}

/** HoldReleased */
export interface HoldReleased {
  released: boolean;
  hold?: HoldView | null;
}

/** A "still editing" hold, as the documents waiting on it show it. */
export interface HoldView {
  document: Named;
  held_by_user_id: string;
  held_by: string;
  note?: string;
  held_at: string;
  long_held?: boolean;
}

/** What a version was built on, and what was built on it. */
export interface Lineage {
  n: number;
  sources?: Array<LineageEdge>;
  dependents?: Array<LineageEdge>;
  citations?: Array<CitedSource>;
  hidden?: number;
}

/** One derivation, with the end the reader did not ask about named. */
export interface LineageEdge {
  id: string;
  dependent_slug: string;
  dependent_doc_id?: string;
  dependent_title: string;
  dependent_n: number;
  source_slug: string;
  source_doc_id?: string;
  source_title: string;
  pinned_n: number;
  source_head_n: number;
  state: string;
  is_stale: boolean;
  asserted_by?: string | null;
  cited_passages?: number;
}

/** What somebody who cannot read a document is told about it. */
export interface LockedDocument {
  open?: boolean;
  title?: string;
  owner_name?: string;
  owner_email?: string;
  asked?: boolean;
  declined?: boolean;
}

/** One person a comment could name, and whether they could read it. */
export interface MentionCandidate {
  user_id: string;
  email: string;
  name: string;
  has_access: boolean;
  pending?: boolean;
}

/** Who can be named here, and what to do about the ones who cannot. */
export interface MentionOptions {
  people?: Array<MentionCandidate>;
  can_grant?: boolean;
  owner_name?: string | null;
  owner_email?: string | null;
}

/** The metadata keys a project's documents carry, and each one's type: text, number, date, boolean or list. */
export interface MetadataSchema {
  keys?: Record<string, string>;
}

/** One source of a document that has moved past the version it was built on. */
export interface MovedSource {
  edge_id: string;
  source: Named;
  pinned_n: number;
  head_n: number;
  behind: number;
  hold?: HoldView | null;
}

/** A paragraph of *this* document that drew on a cited passage. */
export interface MyParagraph {
  chunk_id: string;
  text: string;
  line_from: number;
  line_to: number;
}

/** A document as a reader is shown it. */
export interface Named {
  slug?: string;
  doc_id?: string;
  title?: string;
  visible?: boolean;
}

/** One person in a document, as every other person sees them. */
export interface OccupantView {
  user_id?: string;
  name?: string;
  email?: string;
  session_id?: string;
  colour?: string;
  editing?: boolean;
}

/** One of the organisation's apps, as a document can name it. */
export interface OrganisationApp {
  identity: string;
  app_id: string;
  name: string;
}

/** The organisation's apps a document could be shared with. */
export interface OrganisationApps {
  apps?: Array<OrganisationApp>;
}

/** OwnerTransferred */
export interface OwnerTransferred {
  slug: string;
  owner_user_id: string;
  org_id?: string | null;
}

/** One citable passage of a version: its id and where it sits. */
export interface Passage {
  chunk_id: string;
  line_from: number;
  line_to: number;
}

/** The current version's text, and the passages it is cited by. */
export interface Passages {
  n: number;
  content: string;
  passages?: Array<Passage>;
}

/** Where a document sits, and whether it is put away. */
export interface PlaceDocument {
  parent_id?: string | null;
  to_top?: boolean;
  archived?: boolean | null;
}

/** PlaceHold */
export interface PlaceHold {
  note?: string;
}

/** PostComment */
export interface PostComment {
  version: number;
  body: string;
  quote?: string;
  quote_start?: number | null;
  quote_end?: number | null;
  suggested_text?: string | null;
  parent_id?: string | null;
}

/** A reply in an existing thread. */
export interface PostReply {
  body: string;
  suggested_text?: string | null;
}

/** Every document in a project the caller may open, by title. */
export interface ProjectDocuments {
  project: ProjectRow;
  documents?: Array<SharedDocumentSummary>;
}

/** `dependent_doc_id`'s current version was built on `source_doc_id`: a confirmed link. */
export interface ProjectLink {
  source_doc_id: string;
  source_title?: string;
  dependent_doc_id: string;
  is_stale?: boolean;
}

/** Every confirmed link into a project's documents the caller may open, at their current versions. */
export interface ProjectLinks {
  links?: Array<ProjectLink>;
  hidden?: number;
}

/** ProjectList */
export interface ProjectList {
  projects?: Array<ProjectRow>;
}

/** One current relation from a project's document, both ends named by the client's ids. */
export interface ProjectRelation {
  id: string;
  type: string;
  weight?: number | null;
  state: string;
  stale?: boolean;
  source_doc_id: string;
  source_title: string;
  target_doc_id: string;
  target_title: string;
}

/** ProjectRelations */
export interface ProjectRelations {
  relations: Array<ProjectRelation>;
  hidden?: number;
}

/** One project, as everybody in the organisation may see it. */
export interface ProjectRow {
  project_id: string;
  name: string;
  created_by: string;
  created_at?: string | null;
  metadata_schema?: Record<string, string>;
  relation_types?: Record<string, RelationType>;
}

/** A project's header: what it holds, and what is waiting on somebody. */
export interface ProjectStatus {
  project: ProjectRow;
  document_count?: number;
  version_count?: number;
  stale_count?: number;
  pending_candidates?: number;
  search_available?: boolean;
}

/** A 409 body: the name is in use, and this is the project that has it. */
export interface ProjectTaken {
  detail: string;
  existing: ProjectRow;
}

/** RelationDecision */
export interface RelationDecision {
  state: string;
  reason?: string;
}

/** One relation a version declares: to the target document (its slug), at its head unless `target_n` says. */
export interface RelationDeclaration {
  type: string;
  target: string;
  target_n?: number | null;
  weight?: number | null;
  rationale?: string;
  proposed?: boolean;
}

/** A relation with both ends named for the reader. */
export interface RelationEdge {
  id: string;
  source_id: string;
  source_n: number;
  target_id: string;
  target_n: number;
  target_hash: string;
  type: string;
  weight?: number | null;
  state: string;
  rationale: string;
  declared_by: string;
  decided_by?: string | null;
  reason?: string;
  stale?: boolean;
  source_slug: string;
  source_title: string;
  target_slug: string;
  target_title: string;
}

/** RelationEdges */
export interface RelationEdges {
  relations: Array<RelationEdge>;
}

/** One relation, as stored, with whether its target has moved past the version it was declared against. */
export interface RelationRow {
  id: string;
  source_id: string;
  source_n: number;
  target_id: string;
  target_n: number;
  target_hash: string;
  type: string;
  weight?: number | null;
  state: string;
  rationale: string;
  declared_by: string;
  decided_by?: string | null;
  reason?: string;
  stale?: boolean;
}

/** One relation type of a project's vocabulary, and what it means. */
export interface RelationType {
  description?: string;
}

/** A project's relation types and what each means; empty allows any type. */
export interface RelationVocabulary {
  types?: Record<string, RelationType>;
}

/** Repin */
export interface Repin {
  to_n: number;
}

/** ResolveComment */
export interface ResolveComment {
  status: string;
  resolved_in_n?: number | null;
}

/** Anything a client sends on the socket. */
export interface RoomMessage {
  type?: unknown;
  update?: unknown;
  base_n?: unknown;
  editing?: unknown;
  token?: unknown;
}

/** Who is in the document now. */
export interface RosterFrame {
  type?: "roster";
  here?: Array<OccupantView>;
}

/** Write the edit in progress. */
export interface SaveDraft {
  content: string;
  base_n?: number;
}

/** One passage, and where to find it. */
export interface SearchHit {
  chunk_id: string;
  slug: string;
  doc_id: string;
  title: string;
  text: string;
  line_from: number;
  line_to: number;
  version_n: number;
  score: number;
}

/** SearchResults */
export interface SearchResults {
  hits?: Array<SearchHit>;
  available?: boolean;
}

/** Let them in, or do not. */
export interface SettleAsk {
  granted: boolean;
}

/** SharedDocumentList */
export interface SharedDocumentList {
  items?: Array<SharedDocumentSummary>;
  total?: number;
}

/** What a client may send when publishing. */
export interface SharedDocumentPublish {
  doc_id: string;
  title: string;
  kind?: string;
  version?: number;
  html: string;
  exported_at?: string | null;
  author?: string | null;
  visibility?: string;
  audience?: Array<string>;
  project_id: string;
}

/** The publish response — the URL is the whole point of the call. */
export interface SharedDocumentPublished {
  url: string;
  slug: string;
  version: number;
}

/** One published snapshot, without its page body. */
export interface SharedDocumentSummary {
  slug: string;
  doc_id: string;
  title: string;
  kind: string;
  version: number;
  visibility: string;
  audience?: Array<string>;
  domain?: string | null;
  author?: string | null;
  url: string;
  updated_at?: string | null;
  parent_id?: string | null;
  archived?: boolean;
  metadata?: Record<string, unknown>;
  writers?: Array<string>;
  open_comments?: number;
  total_comments?: number;
}

/** Ask this client for the whole document. */
export interface SnapshotRequest {
  type?: "snapshot";
}

/** One out-of-date document in a tree. */
export interface StaleNode {
  document: Named;
  head_n: number;
  state: string;
  depth: number;
  moved?: Array<MovedSource>;
  waiting_on?: Array<Named>;
  hold?: HoldView | null;
  may_write?: boolean;
}

/** StaleQueue */
export interface StaleQueue {
  rows?: Array<StaleRow>;
}

/** One of this person's documents standing on something that moved. */
export interface StaleRow {
  edge_id: string;
  dependent_slug: string;
  dependent_doc_id?: string;
  dependent_title: string;
  dependent_n: number;
  source_slug: string;
  source_doc_id?: string;
  source_title: string;
  pinned_n: number;
  source_head_n: number;
  behind: number;
  state?: string;
  depth?: number;
  held_by?: string;
  waiting_on?: Array<string>;
  tree_documents?: number;
}

/** What one document's out-of-date tree looks like, from that document. */
export interface StaleTree {
  document: Named;
  state: string;
  roots?: Array<Named>;
  nodes?: Array<StaleNode>;
  documents?: number;
  levels?: number;
  hidden?: number;
  hold?: HoldView | null;
  may_write?: boolean;
  whole?: boolean;
}

/** Who the document should belong to next. */
export interface TransferOwner {
  user_id: string;
}

/** An ancestor that cannot be checked, said rather than skipped. */
export interface UnverifiedAncestor {
  n: number;
  ancestor_id: string;
  ancestor_n: number;
  why: string;
}

/** A rename, a move, an archive, or any combination. */
export interface UpdateFolder {
  name?: string | null;
  parent_id?: string | null;
  to_top?: boolean;
  archived?: boolean | null;
}

/** One relayed change or caret position. */
export interface UpdateFrame {
  type: "edit" | "cursor";
  update?: string | null;
}

/** ValidationError */
export interface ValidationError {
  loc: Array<string | number>;
  msg: string;
  type: string;
  input?: unknown;
  ctx?: Record<string, unknown>;
}

/** VersionList */
export interface VersionList {
  head_n: number;
  versions?: Array<VersionRow>;
}

/** VersionRow */
export interface VersionRow {
  n: number;
  base_n: number;
  content: string;
  sources?: Record<string, unknown>;
  author_email?: string | null;
  created_at?: string | null;
}

/** WriterGrant */
export interface WriterGrant {
  writers?: Array<string>;
}
