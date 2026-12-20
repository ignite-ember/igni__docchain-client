/**
 * Name a thing by the thing: a request takes a group, a type, a project or a document where it takes its id.
 *
 * `type_id: risk` sends `risk.id`, `project_id: register` sends `register.project_id`, `notify: [committee]` sends
 * `group:<committee's id>`, `slug: document` sends `document.slug`. A string is sent as it is.
 */

/** Anything the service answered: a group, a type, a project, a watch, a document, a colleague. */
export type Thing = object;
/** An id, or the thing it is the id of. */
export type Ref = string | Thing;
/** A document's slug, or the document. */
export type Slug = string | Thing;
/** Who a rule, a share or a watch names: a string, or a group, a person or an app. */
export type Subject = string | Thing;

function text(thing: Thing, key: string): string | undefined {
  const value = (thing as Record<string, unknown>)[key];
  return typeof value === "string" && value ? value : undefined;
}

function named(thing: Thing): string {
  return thing.constructor?.name && thing.constructor.name !== "Object" ? thing.constructor.name : "That object";
}

/** The id `name` asks for: the field of that name, or the thing's `id`. */
export function idOf(value: Ref, name = "id"): string {
  if (typeof value === "string") return value;
  const field = name.endsWith("_ids") ? name.slice(0, -1) : name;
  // An approver's `id` is a person's user id or an app's id when it is not a group's; a watch's documents may be
  // named by their slugs.
  const fields = field === "id" ? ["id", "user_id", "app_id"] : field === "document_id" ? [field, "id", "slug"] : [field, "id"];
  for (const key of fields) {
    const found = text(value, key);
    if (found) return found;
  }
  throw new TypeError(`${named(value)} has no ${field} or id to send as ${field}.`);
}

/** A document's slug. */
export function slugOf(value: Slug): string {
  if (typeof value === "string") return value;
  const found = text(value, "slug");
  if (found) return found;
  throw new TypeError(`${named(value)} has no slug to send.`);
}

/** A group as `group:<id>`, a person by user id, an app as `app:<id>`; anything with an `identity`, as that. */
export function subjectOf(value: Subject): string {
  if (typeof value === "string") return value;
  const identity = text(value, "identity");
  if (identity) return identity;
  const id = text(value, "id");
  if (id && "members" in value && "project_id" in value) return `group:${id}`;
  const userId = text(value, "user_id");
  if (userId) return userId;
  const appId = text(value, "app_id");
  if (appId) return `app:${appId}`;
  throw new TypeError(`${named(value)} names nobody: pass a group, a person, an app or a string.`);
}

/** How a request's field names things: an id, a slug, a subject, or another request shape (one, or a list). */
export type Shape = Record<string, "ref" | "slug" | "subject" | { shape: string }>;

/** `value`, sent as the request shape `name`: every field that may name a thing replaced by what names it. */
export function resolve(shapes: Record<string, Shape>, name: string, value: unknown): unknown {
  const shape = shapes[name];
  if (!shape || value === null || typeof value !== "object") return value;
  if (Array.isArray(value)) return value.map((each) => resolve(shapes, name, each));
  const sent: Record<string, unknown> = { ...(value as Record<string, unknown>) };
  for (const [field, kind] of Object.entries(shape)) {
    const current = sent[field];
    if (current === undefined || current === null) continue;
    const one = (each: unknown): unknown => {
      if (typeof kind === "object") return resolve(shapes, kind.shape, each);
      if (typeof each !== "object" || each === null) return each;
      if (kind === "ref") return idOf(each, field);
      if (kind === "slug") return slugOf(each);
      return subjectOf(each);
    };
    sent[field] = Array.isArray(current) ? current.map(one) : one(current);
  }
  return sent;
}
