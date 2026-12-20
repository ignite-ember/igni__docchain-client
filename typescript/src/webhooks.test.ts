/** A webhook's signature: taken when it is DocChain's, under your secret, and fresh; refused otherwise. */
import { createHmac } from "node:crypto";
import { describe, expect, it } from "vitest";

import { verifyWebhook, WebhookRejected } from "./webhooks.js";

const SECRET = "a-secret";
const BODY = JSON.stringify({
  watch_id: "w-1",
  watch_name: "High and open",
  gap: false,
  events: [
    {
      seq: 7,
      at: "2026-12-20T09:14:03Z",
      event: "entering",
      document_id: "d-1",
      slug: "s-1",
      n: 2,
      recipients: [{ user_id: "u-1", email: "cy@acme.test" }],
      recipients_more: false,
    },
  ],
});
const signed = (body = BODY, at = 1_000_000, secret = SECRET) =>
  `t=${at},v1=${createHmac("sha256", secret).update(`${at}.${body}`).digest("hex")}`;

describe("verifyWebhook", () => {
  it("reads a call signed with your secret", async () => {
    const batch = await verifyWebhook(BODY, signed(), SECRET, {
      now: 1_000_010,
    });
    expect(batch.events.map((e) => [e.seq, e.slug])).toEqual([[7, "s-1"]]);
  });

  it.each([
    ["another secret", BODY, signed(BODY, 1_000_000, "another"), 1_000_010],
    ["a changed body", BODY.replace("d-1", "d-2"), signed(), 1_000_010],
    ["too old", BODY, signed(), 1_000_000 + 301],
    ["no time", BODY, "v1=abc", 1_000_010],
  ])("refuses %s", async (_, body, signature, now) => {
    await expect(
      verifyWebhook(body, signature, SECRET, { now }),
    ).rejects.toBeInstanceOf(WebhookRejected);
  });
});
