/** A watch's webhook, as your endpoint receives it: check its signature, then read its events. */
import type { Recipient } from "./models.js";

/** How old a signed call may be, in seconds, before it is taken for a replay. */
export const TOLERANCE = 300;

/** The call was not signed with your secret, or was signed too long ago. */
export class WebhookRejected extends Error {}

/** One event: ids, and the people it tells now. Read the document by its `slug`, as you may. */
export interface WebhookEvent {
  seq: number;
  at: string;
  event: string;
  document_id: string;
  slug: string;
  n: number | null;
  recipients: Recipient[];
  /** More people than `recipients` lists: page on with `docChain.watches.recipients(watchId, seq, { after })`. */
  recipients_more: boolean;
}

/** What one call carries. The `Idempotency-Key` header names it: a repeat of a batch you took is the same. */
export interface WebhookBatch {
  watch_id: string;
  watch_name: string;
  /** Events older than these were dropped with the replay window before they could be sent. */
  gap: boolean;
  events: WebhookEvent[];
}

/**
 * The batch, when `body` (the raw request body) was signed with `secret` within `tolerance` seconds; `signature` is
 * the `X-DocChain-Signature` header. Throws `WebhookRejected` otherwise.
 */
export async function verifyWebhook(
  body: string | Uint8Array,
  signature: string,
  secret: string,
  options: { tolerance?: number; now?: number } = {},
): Promise<WebhookBatch> {
  const parts = Object.fromEntries(
    signature
      .split(",")
      .filter((part) => part.includes("="))
      .map((part) => [
        part.slice(0, part.indexOf("=")),
        part.slice(part.indexOf("=") + 1),
      ]),
  );
  const stamp = parts.t ?? "";
  const given = parts.v1 ?? "";
  if (!/^\d+$/.test(stamp) || !given)
    throw new WebhookRejected("The call carries no DocChain signature.");
  const now = options.now ?? Date.now() / 1000;
  if (Math.abs(now - Number(stamp)) > (options.tolerance ?? TOLERANCE)) {
    throw new WebhookRejected("The call was signed too long ago.");
  }
  const encoder = new TextEncoder();
  const raw = typeof body === "string" ? encoder.encode(body) : body;
  const key = await crypto.subtle.importKey(
    "raw",
    encoder.encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const signed = new Uint8Array([...encoder.encode(`${stamp}.`), ...raw]);
  const expected = [
    ...new Uint8Array(await crypto.subtle.sign("HMAC", key, signed)),
  ]
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
  let differ = expected.length ^ given.length;
  for (let i = 0; i < expected.length; i++)
    differ |= expected.charCodeAt(i) ^ (given.charCodeAt(i) || 0);
  if (differ !== 0)
    throw new WebhookRejected("The call was not signed with your secret.");
  return JSON.parse(new TextDecoder().decode(raw)) as WebhookBatch;
}
