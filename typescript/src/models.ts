/**
 * Every shape the client API sends or answers.
 *
 * GENERATED from openapi.json by tools/codegen.py; do not edit.
 */

import type { Ref, Slug, Subject } from "./refs.js";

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

/** AccessLogEntry */
export interface AccessLogEntry {
  identity: string;
  name: string;
  change: string;
  can: string;
  cause: string;
  by: string;
  at: string;
}

/** Grants `who` `grants` on the type's documents, those `when` holds for. */
export interface AccessRuleInput {
  who: Subject;
  grants: string;
  when?: ConditionInput | null;
}

/** Grants `who` `grants` on the type's documents, those `when` holds for. */
export interface AccessRuleOutput {
  who: string;
  grants: string;
  when?: ConditionOutput | null;
}

/** Somebody in the organisation by user id or address, or an app by `app:<id>`. */
export interface AddMember {
  member: Subject;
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
  halted?: string;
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
  files?: Array<string> | null;
  session_id?: string | null;
}

/** Who decides on a document, and how many must agree; or `stages`, each in turn. */
export interface ApprovalPolicyInput {
  approvers?: Array<Approver>;
  rule?: "any" | "all" | AtLeast;
  stages?: Array<ApprovalStageInput>;
  reasons?: Reasons;
  valid_for_days?: number | null;
}

/** Who decides on a document, and how many must agree; or `stages`, each in turn. */
export interface ApprovalPolicyOutput {
  approvers?: Array<Approver>;
  rule?: "any" | "all" | AtLeast;
  stages?: Array<ApprovalStageOutput>;
  reasons?: Reasons;
  valid_for_days?: number | null;
}

/** One step of an approval in order: its approvers, and how many of them must agree. */
export interface ApprovalStageInput {
  name: string;
  approvers: Array<Approver>;
  rule?: "any" | "all" | AtLeast;
}

/** One step of an approval in order: its approvers, and how many of them must agree. */
export interface ApprovalStageOutput {
  name: string;
  approvers: Array<Approver>;
  rule?: "any" | "all" | AtLeast;
}

/** A person (by user id), an app (by app id), an app's end user (`<app id>/<their id>`), or a project group. */
export interface Approver {
  kind: ApproverKind;
  id: Ref;
}

/** Who an approver is. */
export const ApproverKind = {
  PERSON: "person",
  APP: "app",
  SPACE: "space",
  GROUP: "group",
} as const;
export type ApproverKind = (typeof ApproverKind)[keyof typeof ApproverKind];

/** A request to be let in — for yourself, or for a colleague. */
export interface AskForAccess {
  identity?: string;
  note?: string;
}

/** At least `at_least` of the approvers. */
export interface AtLeast {
  at_least: number;
}

/** One input a decision rested on, as the decider saw it. */
export interface Basis {
  document_id: string;
  n: number;
  chain_hash: string;
  state: string;
}

/** One query of a batch: its text and its own parameters. */
export interface BatchedQuery {
  cypher: string;
  parameters?: Record<string, unknown>;
}

/** One saved query of a batch: its name and its own parameters. */
export interface BatchedSavedQuery {
  name: string;
  parameters?: Record<string, unknown>;
}

/** One statement of a batch: its text and its own parameters. */
export interface BatchedSql {
  sql: string;
  parameters?: Record<string, unknown>;
}

/** One document below another: how far down, how it is reached, its decision and its readiness. */
export interface Below {
  document_id?: string;
  doc_id?: string;
  slug?: string;
  title?: string;
  depth: number;
  via: string;
  decision: DecisionState;
  readiness: ReadinessState;
}

/** BiAppGrantView */
export interface BiAppGrantView {
  app_id: string;
  granted_by: string;
  granted_at: string;
}

/** The apps that may manage BI logins: each its own. */
export interface BiAppGrants {
  apps: Array<BiAppGrantView>;
}

/** A custom view the last build or pass could not make, and what Postgres said. */
export interface BiBrokenView {
  name: string;
  error: string;
}

/** The column a field is in, kept whatever the field is renamed to: by the field's permanent id. */
export interface BiColumnName {
  field_id: Ref;
  column: string;
}

/** A field's value the login may read: one of `values`, as its column reads as text (a list: any of them). */
export interface BiCondition {
  field: string;
  values: Array<string>;
}

/** The next configuration, against the version it was read at (0 when there was none). */
export interface BiConfigChange {
  config: BiConfigInput;
  if_version: number;
}

/** What the organisation's BI export holds beyond its defaults; empty, every type and field as it is. */
export interface BiConfigInput {
  types?: Array<BiTypeConfigInput>;
}

/** What the organisation's BI export holds beyond its defaults; empty, every type and field as it is. */
export interface BiConfigOutput {
  types?: Array<BiTypeConfigOutput>;
}

/** The configuration, and the version a change is made against. */
export interface BiConfigView {
  config: BiConfigOutput;
  version: number;
}

/** What a login may read: the types listed, nothing else. */
export interface BiLimitsInput {
  types?: Array<BiTypeLimit>;
}

/** What a login may read: the types listed, nothing else. */
export interface BiLimitsOutput {
  types?: Array<BiTypeLimit>;
}

/** Where a BI tool connects, and as whom. */
export interface BiLogin {
  host: string;
  port: number;
  database: string;
  user: string;
  password?: string;
}

/** A login's load limits; what is left out stays. */
export interface BiLoginChange {
  connection_limit?: number | null;
  statement_timeout_seconds?: number | null;
}

/** A new login: its name, what it may read, and its load limits (the defaults when left out). */
export interface BiLoginCreate {
  name: string;
  limits?: BiLimitsInput;
  connection_limit?: number | null;
  statement_timeout_seconds?: number | null;
}

/** One change: to which login, what, by whom, when. */
export interface BiLoginEventView {
  login: string;
  action: string;
  detail: Record<string, unknown>;
  by: string;
  at: string;
}

/** BiLoginHistory */
export interface BiLoginHistory {
  events: Array<BiLoginEventView>;
}

/** BiLoginList */
export interface BiLoginList {
  logins: Array<BiLoginView>;
}

/** A login: where it connects and as whom, what it may read, and who made it. */
export interface BiLoginView {
  name: string;
  host: string;
  port: number;
  database: string;
  user: string;
  schema_name: string;
  limits: BiLimitsOutput;
  connection_limit: number;
  statement_timeout_seconds: number;
  enabled: boolean;
  created_by: string;
  created_by_app: string;
  created_at: string;
  password?: string;
}

/** A column on a type's table holding the documents its documents relate to by `type`: the targets (`out`) or the documents pointing at them (`in`), as a list of document ids. */
export interface BiRelationColumn {
  type: string;
  column: string;
  direction?: RelationDirection;
}

/** Whether the export is on, where it is read, and what it holds. */
export interface BiStatus {
  enabled: boolean;
  login?: BiLogin | null;
  tables?: Array<string>;
  built_at?: string | null;
  building?: boolean;
  behind?: number;
  views?: Array<string>;
  broken_views?: Array<BiBrokenView>;
  heartbeat?: string | null;
  last_pass_at?: string | null;
}

/** How one type's table is made. */
export interface BiTypeConfigInput {
  type_id: Ref;
  exclude_fields?: Array<string>;
  relation_columns?: Array<BiRelationColumn>;
  column_names?: Array<BiColumnName>;
}

/** How one type's table is made. */
export interface BiTypeConfigOutput {
  type_id: string;
  exclude_fields?: Array<string>;
  relation_columns?: Array<BiRelationColumn>;
  column_names?: Array<BiColumnName>;
}

/** A type the login may read: every document of it, or only those meeting every condition. */
export interface BiTypeLimit {
  type_id: Ref;
  conditions?: Array<BiCondition>;
}

/** A custom view the organisation keeps in its `bi` schema, made again at every build. */
export interface BiView {
  name: string;
  sql: string;
  created_by_app?: string;
  updated_by?: string;
  updated_at?: string | null;
}

/** A custom view's query: one SELECT over the `bi` schema. */
export interface BiViewChange {
  sql: string;
}

/** Join this folder to a project: after a choice, a search, or `/docchain project use <name>`. */
export interface BindFolder {
  machine_id: string;
  path: string;
  remote?: string | null;
  project_id: Ref;
}

/** A document whose current values a definition change would not keep. */
export interface Blocked {
  document_id: string;
  title?: string;
  field: string;
  detail: string;
}

/** Every undecided or red version above a document, with the path to it. */
export interface BlockedBy {
  versions?: Array<Upstream>;
  hidden?: number;
}

/** BulkAccess */
export interface BulkAccess {
  documents: Array<BulkDocumentAccess>;
}

/** BulkAccessDone */
export interface BulkAccessDone {
  slugs: Array<string>;
  refused?: Array<BulkRefused>;
  dry_run?: boolean;
}

/** BulkDelete */
export interface BulkDelete {
  slugs: Array<Slug>;
}

/** BulkDeleted */
export interface BulkDeleted {
  slugs: Array<string>;
  refused?: Array<BulkRefused>;
  dry_run?: boolean;
}

/** One document to publish, and what its first version says, if anything. */
export interface BulkDocument {
  doc_id: string;
  title: string;
  kind?: string;
  html?: string;
  visibility?: string;
  audience?: Array<Subject>;
  writers?: Array<Subject> | null;
  type?: string | null;
  content?: string | null;
  metadata?: Record<string, unknown> | null;
  relations?: Array<RelationDeclaration> | null;
}

/** One document's readers to add and writers to set. */
export interface BulkDocumentAccess {
  slug: Slug;
  readers?: Array<Subject>;
  writers?: Array<Subject> | null;
}

/** BulkDocumentDone */
export interface BulkDocumentDone {
  doc_id: string;
  slug: string;
  n?: number;
  outcome?: BulkOutcome;
}

/** BulkDocuments */
export interface BulkDocuments {
  documents: Array<BulkDocument>;
}

/** BulkDocumentsDone */
export interface BulkDocumentsDone {
  documents: Array<BulkDocumentDone>;
  refused?: Array<BulkRefused>;
  dry_run?: boolean;
}

/** One document moved along one of its type's transitions. */
export interface BulkMove {
  slug: Slug;
  to: string;
  reason?: string;
}

/** BulkMoveDone */
export interface BulkMoveDone {
  slug: string;
  state: string;
}

/** BulkMoves */
export interface BulkMoves {
  moves: Array<BulkMove>;
}

/** BulkMovesDone */
export interface BulkMovesDone {
  moves: Array<BulkMoveDone>;
  refused?: Array<BulkRefused>;
  dry_run?: boolean;
}

/** What one bulk item did. */
export const BulkOutcome = {
  CREATED: "created",
  UPDATED: "updated",
  UNCHANGED: "unchanged",
} as const;
export type BulkOutcome = (typeof BulkOutcome)[keyof typeof BulkOutcome];

/** An item a call that keeps going left out: by its place, with what its single request would have answered. */
export interface BulkRefused {
  i: number;
  name: string;
  status: number;
  detail: string;
}

/** The next version of one document. */
export interface BulkVersion {
  slug: Slug;
  base_n: number;
  content: string;
  metadata?: Record<string, unknown> | null;
  relations?: Array<RelationDeclaration> | null;
  files?: Array<string> | null;
}

/** BulkVersionDone */
export interface BulkVersionDone {
  slug: string;
  n: number;
  head_n: number;
}

/** BulkVersions */
export interface BulkVersions {
  versions: Array<BulkVersion>;
}

/** BulkVersionsDone */
export interface BulkVersionsDone {
  versions: Array<BulkVersionDone>;
  refused?: Array<BulkRefused>;
  dry_run?: boolean;
}

/** A carrying rule as a person writes it: by names. */
export interface CarryRuleInput {
  grants?: string;
  to: string;
  fields: Array<string>;
  via: Array<string>;
  hops?: number;
  from?: Array<string>;
  when?: ConditionInput | null;
}

/** A carrying rule as a person writes it: by names. */
export interface CarryRuleOutput {
  grants?: string;
  to: string;
  fields: Array<string>;
  via: Array<string>;
  hops?: number;
  from?: Array<string>;
  when?: ConditionOutput | null;
}

/** A project's carrying rules (`docs/ACCESS_RULES.md`, "Carrying by named fields"). */
export interface Carrying {
  rules?: Array<CarryRuleInput>;
}

/** CarryingView */
export interface CarryingView {
  rules: Array<CarryRuleOutput>;
  warnings?: Array<string>;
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
  decisions?: LedgerReport | null;
}

/** The type's next definition, against the version it was read at. */
export interface ChangeType {
  definition: TypeDefinitionInput;
  if_version: number;
}

/** One choice, by its key: what people see, a number, whether it is still offered. */
export interface ChoiceDetailInput {
  key: string;
  label?: string;
  value?: number | string | null;
  retired?: boolean;
}

/** One choice, by its key: what people see, a number, whether it is still offered. */
export interface ChoiceDetailOutput {
  key: string;
  label?: string;
  value?: string | null;
  retired?: boolean;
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

/** What a computed field's expression gives. */
export const ComputedResult = {
  NUMBER: "number",
  TEXT: "text",
  DATE: "date",
  BOOLEAN: "boolean",
} as const;
export type ComputedResult = (typeof ComputedResult)[keyof typeof ComputedResult];

/** Exactly one of: `all`, `any`, `not`, a field comparison, `state`, or `within`. */
export interface ConditionInput {
  all?: Array<ConditionInput> | null;
  any?: Array<ConditionInput> | null;
  not?: ConditionInput | null;
  field?: string | null;
  op?: "eq" | "ne" | "in" | "lt" | "lte" | "gt" | "gte" | "is_null" | null;
  value?: unknown;
  state?: Array<string> | null;
  within?: Within | null;
}

/** Exactly one of: `all`, `any`, `not`, a field comparison, `state`, or `within`. */
export interface ConditionOutput {
  all?: Array<ConditionOutput> | null;
  any?: Array<ConditionOutput> | null;
  not?: ConditionOutput | null;
  field?: string | null;
  op?: "eq" | "ne" | "in" | "lt" | "lte" | "gt" | "gte" | "is_null" | null;
  value?: unknown;
  state?: Array<string> | null;
  within?: Within | null;
}

/** A folder to make, and optionally the id it already has. */
export interface CreateFolder {
  name: string;
  parent_id?: Ref | null;
  folder_id?: Ref;
}

/** A name somebody typed. */
export interface CreateProject {
  name: string;
}

/** The first stage still waiting for approvals on the head version. */
export interface CurrentApprovalStage {
  name: string;
  approvers?: Array<NamedApprover>;
}

/** What a query returned, or why it did not run. */
export interface CypherAnswer {
  columns?: Array<string>;
  rows?: Array<Record<string, unknown>>;
  truncated?: boolean;
  error?: string;
  retry_after?: number | null;
}

/** DecideEdge */
export interface DecideEdge {
  state: string;
}

/** One ledger entry as a reader sees it. */
export interface DecisionEntry {
  seq: number;
  kind: string;
  version_n: number;
  actor_kind: string;
  actor_id: string;
  actor_name?: string;
  acting_for?: string;
  device_key_id?: string;
  signed_payload?: string;
  signature?: string;
  reason?: string;
  basis?: Array<Basis>;
  policy?: ApprovalPolicyOutput | null;
  policy_source?: string;
  valid_until?: string | null;
  created_at: string;
  entry_hash: string;
}

/** A `decided` event's ledger entry: its place in the document's ledger, and what it decided. */
export interface DecisionMark {
  seq: number;
  kind: string;
}

/** Why, where the policy asks for a reason; and, for a decision signed on a phone, the signature. */
export interface DecisionReason {
  reason?: string;
  device_key_id?: Ref;
  signed_payload?: string;
  signature?: string;
}

/** A version's decision state. */
export const DecisionState = {
  NOT_REQUIRED: "not_required",
  PENDING: "pending",
  APPROVED: "approved",
  REJECTED: "rejected",
  WITHDRAWN: "withdrawn",
  EXPIRED: "expired",
} as const;
export type DecisionState = (typeof DecisionState)[keyof typeof DecisionState];

/** A type as `define` left it, and what that took. */
export interface DefinedType {
  type: DocumentType;
  outcome: "created" | "unchanged" | "changed";
}

/** A document marked deleted, as its deleter may see it. */
export interface DeletedDocument {
  slug: string;
  doc_id?: string;
  title: string;
  project_id?: string | null;
  type_id?: string | null;
  deleted_at: string;
  deleted_by: string;
}

/** A page of documents marked deleted, the latest first; `next` asks for the page after it. */
export interface DeletedDocuments {
  documents?: Array<DeletedDocument>;
  next?: string | null;
}

/** A field taken off a type: hidden from every read, filter, graph and export, its values kept in the versions. */
export interface DeletedFieldInput {
  field: FieldDefinitionInput;
  deleted_at: string;
  deleted_by?: string;
}

/** A field taken off a type: hidden from every read, filter, graph and export, its values kept in the versions. */
export interface DeletedFieldOutput {
  field: FieldDefinitionOutput;
  deleted_at: string;
  deleted_by?: string;
}

/** Documents to undelete or purge together, by slug. */
export interface DeletedSlugs {
  slugs: Array<Slug>;
}

/** DocumentAccessLog */
export interface DocumentAccessLog {
  entries?: Array<AccessLogEntry>;
}

/** DocumentAccessView */
export interface DocumentAccessView {
  people?: Array<WhoHasAccess>;
}

/** A document's decisions: its policy, each version's state, and the whole ledger. */
export interface DocumentDecisions {
  head_n: number;
  policy?: ApprovalPolicyOutput | null;
  policy_source?: string;
  state: DecisionState;
  versions?: Array<VersionDecision>;
  entries?: Array<DecisionEntry>;
  approvers?: Array<NamedApprover>;
  current_stage?: CurrentApprovalStage | null;
  yours?: YourDecisions;
}

/** One named person on a document, and what they may do. */
export interface DocumentPerson {
  identity: string;
  user_id?: string;
  email?: string;
  name?: string;
  role?: string;
  is_app?: boolean;
  is_group?: boolean;
  is_space?: boolean;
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

/** A project's type, at its current definition. */
export interface DocumentType {
  id: string;
  project_id: string;
  version: number;
  definition: TypeDefinitionOutput;
  updated_by?: string;
  updated_at?: string | null;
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

/** One head version that needs a decision, now or by a date. */
export interface DueDecision {
  document_id: string;
  slug: string;
  title: string;
  n: number;
  kind: DueKind;
  at?: string | null;
  approvers?: Array<string>;
}

/** What is due, the soonest expiry first, then what awaits a decision. */
export interface DueDecisions {
  rows?: Array<DueDecision>;
}

/** Why a version is due. */
export const DueKind = {
  AWAITING: "awaiting",
  EXPIRES: "expires",
  EXPIRED: "expired",
} as const;
export type DueKind = (typeof DueKind)[keyof typeof DueKind];

/** `days` after (before, when negative) a document's date field (`field:<name>`) or the time it entered its state (`state`), at a specific time of day in a time zone. */
export interface DueMoment {
  of: string;
  days: number;
  zone?: string;
  at?: string | null;
  every_days?: number | null;
  late?: boolean;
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

/** How many deleted documents' tombstones were erased. */
export interface ErasedDocuments {
  erased: number;
}

/** What to export: every document the caller may see in a project, of a type, or that their own query names. */
export interface ExportAsked {
  project_id?: Ref | null;
  type?: string | null;
  cypher?: string | null;
  parameters?: Record<string, unknown>;
}

/** ExportPage */
export interface ExportPage {
  export_id: string;
  count: number;
  expires_at: string;
  items: Array<ExportedVersion>;
  next_after?: number | null;
}

/** ExportStarted */
export interface ExportStarted {
  export_id: string;
  count: number;
  created_at: string;
  expires_at: string;
}

/** One document of an export, as its pinned version holds it; `removed` once the document is gone. */
export interface ExportedVersion {
  i: number;
  document_id: string;
  n: number;
  removed?: boolean;
  slug?: string;
  title?: string;
  created_at?: string | null;
  author_id?: string;
  acting_for?: string;
  chain_hash?: string;
  values?: Record<string, unknown>;
  content?: string | null;
}

/** One field of a type. */
export interface FieldDefinitionInput {
  id?: string;
  name: string;
  label?: string;
  description?: string;
  type: FieldType;
  required?: boolean;
  filterable?: boolean;
  default?: unknown;
  multiline?: boolean;
  scale?: number;
  with_time?: boolean;
  choices?: Array<string>;
  choice_details?: Array<ChoiceDetailInput>;
  fixed_choices?: boolean;
  removed_choices?: Array<string>;
  multiple?: boolean;
  system?: string;
  grants?: "" | "read" | "write";
  columns?: Array<FieldDefinitionInput>;
  unique?: boolean;
  expression?: string;
  result?: ComputedResult;
  json_schema?: Record<string, unknown> | null;
  group?: string;
  protected?: boolean;
  retired?: boolean;
  library?: boolean;
  writers?: Array<Subject>;
}

/** One field of a type. */
export interface FieldDefinitionOutput {
  id?: string;
  name: string;
  label?: string;
  description?: string;
  type: FieldType;
  required?: boolean;
  filterable?: boolean;
  default?: unknown;
  multiline?: boolean;
  scale?: number;
  with_time?: boolean;
  choices?: Array<string>;
  choice_details?: Array<ChoiceDetailOutput>;
  fixed_choices?: boolean;
  removed_choices?: Array<string>;
  multiple?: boolean;
  system?: string;
  grants?: "" | "read" | "write";
  columns?: Array<FieldDefinitionOutput>;
  unique?: boolean;
  expression?: string;
  result?: ComputedResult;
  json_schema?: Record<string, unknown> | null;
  group?: string;
  protected?: boolean;
  retired?: boolean;
  library?: boolean;
  writers?: Array<string>;
}

/** A named group of a type's fields, shown together; groups show in the order the type lists them. */
export interface FieldGroup {
  name: string;
  label?: string;
  description?: string;
}

/** FieldLibrary */
export interface FieldLibrary {
  fields?: Array<LibraryField>;
}

/** What a field holds. */
export const FieldType = {
  TEXT: "text",
  NUMBER: "number",
  DATE: "date",
  BOOLEAN: "boolean",
  CHOICE: "choice",
  PERSON: "person",
  REFERENCE: "reference",
  LINK: "link",
  LIST: "list",
  TABLE: "table",
  COMPUTED: "computed",
  JSON: "json",
} as const;
export type FieldType = (typeof FieldType)[keyof typeof FieldType];

/** One field of a typed document, with its value. */
export interface FieldValue {
  field: FieldDefinitionOutput;
  value?: unknown;
  missing?: boolean;
}

/** Where a file opens, for a minute. */
export interface FileLink {
  url: string;
  expires_at: string;
  name: string;
  size: number;
  content_type: string;
}

/** FileList */
export interface FileList {
  files: Array<FileRow>;
}

/** A file of a document. */
export interface FileRow {
  id: string;
  name: string;
  content_type: string;
  size: number;
  sha256: string;
  checked: string;
  stored: boolean;
  current?: boolean;
  about?: string;
  added_by?: string;
  added_at?: string | null;
  removed_at?: string | null;
  removed_why?: string;
}

/** The connected store, without its credentials: those are never answered. */
export interface FileStoreShown {
  endpoint: string;
  region: string;
  bucket: string;
  folder: string;
  updated_by: string;
  updated_at: string;
}

/** Whether files can be added, and for an organisation's admin, where they go and what waits. */
export interface FileStoreStatus {
  connected: boolean;
  max_bytes: number;
  scanned: boolean;
  store?: FileStoreShown | null;
  files?: number | null;
  bytes?: number | null;
  waiting?: number | null;
  waiting_since?: string | null;
  waiting_error?: string;
}

/** Which of a watch's moments a `due` event is of: its place in the watch's `due` list, and what it counted from. */
export interface FiredMoment {
  index: number;
  of: string;
  days: number;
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

/** How to reach a graph: checked by connecting before it is kept. */
export interface GraphConnection {
  uri: string;
  username?: string;
  password: string;
  database?: string;
}

/** Each query's answer, in the order asked; a query refused or failed says why in its own `error`. */
export interface GraphCypherAnswers {
  answers: Array<CypherAnswer>;
}

/** Several queries answered as one, from one reading of what the caller may see: a dashboard's widgets. */
export interface GraphCypherBatch {
  queries: Array<BatchedQuery>;
  project_id?: Ref | null;
  max_rows?: number | null;
  timeout?: number | null;
}

/** A read-only query, its parameters, and where it reads. */
export interface GraphCypherQuery {
  cypher: string;
  parameters?: Record<string, unknown>;
  project_id?: Ref | null;
  semantic_query?: string;
  max_rows?: number | null;
  timeout?: number | null;
}

/** An organisation's graph as the settings page shows it. */
export interface GraphShown {
  org_id: string;
  configured: boolean;
  uri?: string;
  username?: string;
  database?: string;
  updated_by?: string;
  updated_at?: string | null;
}

/** A project's group, or the organisation's, and who is in it. */
export interface Group {
  id: string;
  project_id: string;
  name: string;
  label?: string;
  members?: Array<string>;
}

/** One change to a group. */
export interface GroupChange {
  action: string;
  subject: string;
  by: string;
  at: string;
}

/** GroupHistory */
export interface GroupHistory {
  changes?: Array<GroupChange>;
}

/** GroupList */
export interface GroupList {
  groups?: Array<Group>;
}

/** A group's name (lowercase, permanent in nothing but spelling) and label. */
export interface GroupName {
  name: string;
  label?: string;
}

/** GroupRefusal */
export interface GroupRefusal {
  detail: string;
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

/** Everything that rests on a document, however far down. */
export interface Impact {
  documents?: Array<Below>;
  hidden?: number;
  truncated?: boolean;
}

/** A file with the document it is on. */
export interface KnownFileRow {
  id: string;
  name: string;
  size: number;
  content_type: string;
  about: string;
  added_by: string;
  added_at: string;
  slug: string;
  title: string;
}

/** KnownFiles */
export interface KnownFiles {
  files: Array<KnownFileRow>;
  next?: string;
}

/** The first entry of a ledger that does not hold. */
export interface LedgerBreak {
  seq: number;
  kind: string;
  detail: string;
}

/** One document's ledger, walked. */
export interface LedgerReport {
  entries?: number;
  head_seq?: number;
  head_hash?: string;
  broken?: LedgerBreak | null;
}

/** Libraries */
export interface Libraries {
  published?: Array<PublishedLibrary>;
  offered?: Array<OfferedLibrary>;
}

/** A field of a project's field library, and the types using it. */
export interface LibraryField {
  name: string;
  definition: FieldDefinitionOutput;
  version: number;
  used_by?: Array<string>;
}

/** A field of the project's library, against the version it was read at (0 for a new one). */
export interface LibraryFieldChange {
  definition: FieldDefinitionInput;
  if_version?: number;
}

/** LibraryView */
export interface LibraryView {
  id: string;
  name: string;
  org_id: string;
  project_id: string;
  newest_release?: number;
  allowed_organisations?: Array<string>;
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

/** Which documents a caller may take an action on: the rest refused, a document they may not read among them. */
export interface MayAnswer {
  action: string;
  allowed: Array<string>;
  refused: Array<string>;
}

/** Whether the caller may take one of a type's own actions on these documents. */
export interface MayAsked {
  action: string;
  documents: Array<string>;
  person?: string;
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

/** Move a typed document to another of its type's states. */
export interface Move {
  to: string;
  reason?: string;
}

/** A transition out of the document's current state, and whether the reader may make it. */
export interface MoveView {
  to: string;
  to_label?: string;
  label?: string;
  allowed: boolean;
  why?: string;
  reason?: string;
  requires_approval?: boolean;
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

/** An approver with the name to show. */
export interface NamedApprover {
  kind: string;
  id: string;
  identity: string;
  name: string;
}

/** A file about to be sent. */
export interface NewFile {
  name: string;
  content_type?: string;
  size?: number | null;
  about?: string;
}

/** A bucket to connect. */
export interface NewFileStore {
  endpoint: string;
  region?: string;
  bucket: string;
  folder?: string;
  access_key: string;
  secret_key: string;
}

/** NewLibrary */
export interface NewLibrary {
  name?: string;
  allowed_organisations?: Array<string>;
}

/** NewRelease */
export interface NewRelease {
  notes?: string;
  document_versions?: Record<string, number>;
}

/** NewReplica */
export interface NewReplica {
  uri: string;
  username?: string;
  password: string;
  database?: string;
  name: string;
}

/** A condition over documents, and who is told when a document starts or stops meeting it. */
export interface NewWatch {
  name: string;
  project_id?: Ref | null;
  type_id?: Ref | null;
  document_ids?: Array<Ref>;
  condition?: ConditionInput | null;
  fires?: WatchFires;
  fields?: Array<string>;
  due?: Array<DueMoment>;
  skip_actor?: boolean;
  notify?: Array<Subject>;
}

/** A document not undeleted, and why. */
export interface NotUndeleted {
  slug: string;
  reason: string;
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

/** A library offered to the caller's organisation, and where it is held there, once accepted. */
export interface OfferedLibrary {
  id: string;
  name: string;
  org_id: string;
  project_id: string;
  newest_release?: number;
  allowed_organisations?: Array<string>;
  accepted?: boolean;
  copy_project_id?: string;
  release_n?: number;
  error?: string;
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

/** An organisation's graph as DocChain keeps it: never the password. */
export interface OrganisationStorage {
  org_id: string;
  name: string;
  graph: GraphShown;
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
  parent_id?: Ref | null;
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
  parent_id?: Ref | null;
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
  next?: string | null;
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
  carrying?: Array<StoredCarryRule>;
  saved_query_saver_ids?: Array<string>;
  locked_by?: string;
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

/** A library of the caller's organisation: to whom it is offered, its releases, who holds which. */
export interface PublishedLibrary {
  id: string;
  name: string;
  org_id: string;
  project_id: string;
  newest_release?: number;
  allowed_organisations?: Array<string>;
  offered_to?: Array<string>;
  releases?: Array<ReleaseView>;
  subscribers?: Array<SubscriberView>;
}

/** What was purged, ends of chains first; or, refused, what blocks it and nothing purged. */
export interface PurgeAnswer {
  purged?: Array<PurgedDocument>;
  blocked?: Array<PurgeBlock>;
  dry_run?: boolean;
}

/** Why one document cannot be purged now. */
export interface PurgeBlock {
  slug: string;
  title: string;
  reason: string;
}

/** A document purged, or that would be. */
export interface PurgedDocument {
  slug: string;
  title: string;
}

/** A document's readiness, and why. */
export interface Readiness {
  state: ReadinessState;
  decision: DecisionState;
  head_n: number;
  causes?: Array<Upstream>;
  blocked_by?: Array<Upstream>;
  requires_unapproved?: Array<Upstream>;
  built_on_pending?: Array<Upstream>;
  required_by?: number;
  hidden?: number;
}

/** Whether a document is ready to act on, worst first. */
export const ReadinessState = {
  REJECTED: "rejected",
  HALTED: "halted",
  BLOCKED: "blocked",
  PENDING: "pending",
  STALE: "stale",
  READY: "ready",
} as const;
export type ReadinessState = (typeof ReadinessState)[keyof typeof ReadinessState];

/** Whether each kind of decision must give a reason. */
export interface Reasons {
  approve?: "optional" | "required";
  reject?: "optional" | "required";
  withdraw?: "optional" | "required";
}

/** One person an event tells: their igni user id and address (an app's member id, for an app in a group). */
export interface Recipient {
  user_id: string;
  email?: string;
}

/** The people an event tells, in user id order, and whether there are more after them. */
export interface Recipients {
  recipients: Array<Recipient>;
  more: boolean;
}

/** RelationDecision */
export interface RelationDecision {
  state: string;
  reason?: string;
}

/** One relation a version declares: to the target document (its slug), at its head unless `target_n` says. */
export interface RelationDeclaration {
  type: string;
  target: Slug;
  target_n?: number | null;
  weight?: number | null;
  rationale?: string;
  proposed?: boolean;
}

/** Which way a relation column reads: what a document relates to, or what relates to it. */
export const RelationDirection = {
  OUT: "out",
  IN: "in",
} as const;
export type RelationDirection = (typeof RelationDirection)[keyof typeof RelationDirection];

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
  carries_access?: "" | "read" | "write";
}

/** A project's relation types and what each means; empty allows any type. */
export interface RelationVocabulary {
  types?: Record<string, RelationType>;
}

/** ReleaseView */
export interface ReleaseView {
  n: number;
  notes: string;
  documents: number;
  released_at: string;
}

/** Repin */
export interface Repin {
  to_n: number;
}

/** A replica as the settings page shows it: never the password. */
export interface ReplicaShown {
  id: string;
  name: string;
  uri: string;
  username: string;
  database: string;
  state: string;
  error?: string;
  updated_at?: string | null;
}

/** ResolveComment */
export interface ResolveComment {
  status: string;
  resolved_in_n?: number | null;
}

/** Document ids, as a relation or a field holds them. */
export interface ResolveDocuments {
  ids: Array<string>;
}

/** One id: a document you may open, one that was deleted, or neither (or one you may not open). */
export interface ResolvedDocument {
  id: string;
  status: ResolvedStatus;
  slug?: string;
  title?: string;
  removed_at?: string | null;
  last_n?: number;
  last_hash?: string;
}

/** ResolvedDocuments */
export interface ResolvedDocuments {
  documents: Array<ResolvedDocument>;
}

/** What a document id names now. */
export const ResolvedStatus = {
  LIVE: "live",
  DELETED: "deleted",
  REMOVED: "removed",
  UNKNOWN: "unknown",
} as const;
export type ResolvedStatus = (typeof ResolvedStatus)[keyof typeof ResolvedStatus];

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

/** A run of a saved query: parameters of its own, over the defaults. */
export interface RunSavedQuery {
  parameters?: Record<string, unknown>;
  semantic_query?: string;
  max_rows?: number | null;
  timeout?: number | null;
  every_project?: boolean;
}

/** Write the edit in progress. */
export interface SaveDraft {
  content: string;
  base_n?: number;
}

/** SavedQueries */
export interface SavedQueries {
  queries: Array<SavedQueryView>;
}

/** A query to keep on a project, by name: its Cypher, what it is for, and its parameters' defaults. */
export interface SavedQuery {
  description?: string;
  cypher: string;
  parameters?: Record<string, unknown>;
  if_version?: number;
}

/** Each saved query's answer, in the order asked; a query refused or failed says why in its own `error`. */
export interface SavedQueryAnswers {
  answers: Array<CypherAnswer>;
}

/** Several saved queries answered as one, from one reading of what the caller may see. */
export interface SavedQueryBatch {
  queries: Array<BatchedSavedQuery>;
  semantic_query?: string;
  max_rows?: number | null;
  timeout?: number | null;
  every_project?: boolean;
}

/** Who may save a project's queries besides creator and admin: identities (group:<id>, user id, app:<id>). */
export interface SavedQuerySavers {
  saver_ids?: Array<Ref>;
}

/** SavedQueryView */
export interface SavedQueryView {
  project_id: string;
  name: string;
  description: string;
  cypher: string;
  parameters: Record<string, unknown>;
  version: number;
  updated_by: string;
  updated_at: string;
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
  audience?: Array<Subject>;
  project_id: Ref;
  approval_policy?: ApprovalPolicyInput | null;
  type?: string | null;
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

/** What a statement returned, or why it did not run. */
export interface SqlAnswer {
  columns?: Array<string>;
  rows?: Array<Array<unknown>>;
  truncated?: boolean;
  error?: string;
}

/** Each statement's answer, in the order asked; one refused or failed says why in its own `error`. */
export interface SqlAnswers {
  answers: Array<SqlAnswer>;
}

/** Several statements answered as one read, in one transaction: a page's tables. */
export interface SqlBatch {
  queries: Array<BatchedSql>;
  project_id?: Ref | null;
  max_rows?: number | null;
  timeout?: number | null;
}

/** A read-only query, its parameters, and where it reads. */
export interface SqlQuery {
  sql: string;
  parameters?: Record<string, unknown>;
  project_id?: Ref | null;
  timeout?: number | null;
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

/** One state a document of the type can be in. */
export interface StateDefinition {
  id?: string;
  name: string;
  label?: string;
  initial?: boolean;
  final?: boolean;
  closed?: boolean;
}

/** Where a typed document stands among its type's states. */
export interface StateView {
  id: string;
  name: string;
  label?: string;
  final?: boolean;
}

/** StorageReplicas */
export interface StorageReplicas {
  replicas: Array<ReplicaShown>;
}

/** A carrying rule as a project keeps it: by the permanent ids of its types and fields. */
export interface StoredCarryRule {
  grants?: string;
  to_type_id: string;
  field_ids: Array<string>;
  via: Array<string>;
  hops?: number;
  from_type_ids?: Array<string>;
  when?: ConditionOutput | null;
}

/** An organisation holding a library: the release it holds, and why the last copy failed, if it did. */
export interface SubscriberView {
  org_id: string;
  release_n: number;
  error?: string;
  copied_at?: string | null;
}

/** Who the document should belong to next. */
export interface TransferOwner {
  user_id: Ref;
}

/** A move from one state to another: who may make it, and what it needs. */
export interface TransitionDefinition {
  id?: string;
  from_state: string;
  to_state: string;
  label?: string;
  by?: Array<Subject>;
  reason?: "optional" | "required";
  requires_approval?: boolean;
}

/** One definition of a type, kept: who changed it to this, and when. */
export interface TypeChange {
  version: number;
  definition: TypeDefinitionOutput;
  changed_by: string;
  changed_at: string;
}

/** What a type is: its name, its fields, and the states its documents move through. */
export interface TypeDefinitionInput {
  name: string;
  label?: string;
  description?: string;
  fields?: Array<FieldDefinitionInput>;
  field_groups?: Array<FieldGroup>;
  states?: Array<StateDefinition>;
  transitions?: Array<TransitionDefinition>;
  access?: Array<AccessRuleInput>;
  actions?: Array<string>;
  owner_follows_rules?: boolean;
  deleted_fields?: Array<DeletedFieldInput>;
}

/** What a type is: its name, its fields, and the states its documents move through. */
export interface TypeDefinitionOutput {
  name: string;
  label?: string;
  description?: string;
  fields?: Array<FieldDefinitionOutput>;
  field_groups?: Array<FieldGroup>;
  states?: Array<StateDefinition>;
  transitions?: Array<TransitionDefinition>;
  access?: Array<AccessRuleOutput>;
  actions?: Array<string>;
  owner_follows_rules?: boolean;
  deleted_fields?: Array<DeletedFieldOutput>;
}

/** TypeHistory */
export interface TypeHistory {
  changes?: Array<TypeChange>;
}

/** TypeList */
export interface TypeList {
  types?: Array<DocumentType>;
}

/** TypeRefusal */
export interface TypeRefusal {
  detail: string;
  blocked?: Array<Blocked>;
}

/** A document's type and its fields' values, at its head; `type` is None for a note. */
export interface TypedFields {
  type?: DocumentType | null;
  fields?: Array<FieldValue>;
  missing?: Array<string>;
  state?: StateView | null;
  moves?: Array<MoveView>;
}

/** Each document undeleted on its own: those done, and those refused. */
export interface UndeletedDocuments {
  undeleted?: Array<string>;
  refused?: Array<NotUndeleted>;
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
  parent_id?: Ref | null;
  to_top?: boolean;
  archived?: boolean | null;
}

/** One relayed change or caret position. */
export interface UpdateFrame {
  type: "edit" | "cursor";
  update?: string | null;
}

/** One version above the document, how it is reached, and its state. */
export interface Upstream {
  document_id: string;
  doc_id?: string;
  slug?: string;
  title?: string;
  visible?: boolean;
  n: number;
  state: DecisionState;
  via: string;
  path?: Array<Array<unknown>>;
  depth?: number;
  through_doc_id?: string;
  through_title?: string;
  through_visible?: boolean;
  gating: boolean;
  moved?: boolean;
  superseded?: boolean;
  behind_moved?: boolean;
}

/** ValidationError */
export interface ValidationError {
  loc: Array<string | number>;
  msg: string;
  type: string;
  input?: unknown;
  ctx?: Record<string, unknown>;
}

/** One version's decision state, and who stands behind it. */
export interface VersionDecision {
  n: number;
  state: DecisionState;
  approved_by?: Array<string>;
  withdrawn_by?: Array<string>;
  rejected_by?: string;
  valid_until?: string | null;
}

/** A file a version carries. */
export interface VersionFileRow {
  id: string;
  name: string;
  size: number;
  content_type: string;
  sha256: string;
  checked?: string;
  removed_at?: string | null;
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
  acting_for?: string | null;
  created_at?: string | null;
  files?: Array<VersionFileRow>;
}

/** What changes; the rest stays. */
export interface WatchChange {
  if_version: number;
  name?: string | null;
  condition?: ConditionInput | null;
  fires?: WatchFires | null;
  fields?: Array<string> | null;
  due?: Array<DueMoment> | null;
  skip_actor?: boolean | null;
  notify?: Array<Subject> | null;
}

/** One event: ids only. */
export interface WatchEventView {
  seq: number;
  at: string;
  watch_id: string;
  event: string;
  document_id: string;
  slug: string;
  n: number | null;
  moment?: FiredMoment | null;
  decision?: DecisionMark | null;
}

/** The events after your cursor that tell you, oldest first. */
export interface WatchEventsView {
  events: Array<WatchEventView>;
  next: number;
}

/** What a watch tells of. */
export const WatchFires = {
  ENTERING: "entering",
  LEAVING: "leaving",
  BOTH: "both",
  CHANGED: "changed",
  DECISIONS: "decisions",
} as const;
export type WatchFires = (typeof WatchFires)[keyof typeof WatchFires];

/** WatchSettingsChange */
export interface WatchSettingsChange {
  retention_days: number;
}

/** The organisation's settings for its watches. */
export interface WatchSettingsView {
  retention_days: number;
}

/** A watch as its owner reads it. */
export interface WatchView {
  id: string;
  name: string;
  project_id: string | null;
  type_id: string | null;
  document_ids: Array<string>;
  condition: ConditionOutput | null;
  fires: string;
  fields?: Array<string>;
  due?: Array<DueMoment>;
  skip_actor?: boolean;
  notify: Array<string>;
  state: string;
  version: number;
  created_at: string;
  webhook?: WebhookView | null;
}

/** WatchesView */
export interface WatchesView {
  watches: Array<WatchView>;
}

/** The webhook as set, and its signing secret: shown this once. */
export interface WebhookSecret {
  webhook: WebhookView;
  secret: string;
}

/** Where to send a watch's events. */
export interface WebhookSet {
  url: string;
}

/** A watch's webhook, and how its sending goes. */
export interface WebhookView {
  url: string;
  state: string;
  delivered_seq: number;
  delivered_at: string | null;
  failing_since: string | null;
  last_error: string;
}

/** WhoHasAccess */
export interface WhoHasAccess {
  identity: string;
  name: string;
  can: string;
  why?: Array<string>;
}

/** True of a document that relates by `relation` to `document`, directly or through others. */
export interface Within {
  relation: string;
  document: string;
}

/** WriterGrant */
export interface WriterGrant {
  writers?: Array<Subject>;
}

/** What the reader may do on the head version, so a page offers only that. */
export interface YourDecisions {
  approver?: boolean;
  wrote_head?: boolean;
  may_approve?: boolean;
  may_reject?: boolean;
  may_withdraw?: boolean;
  may_set_policy?: boolean;
}
