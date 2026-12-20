/**
 * Watches: made by their owner, and followed: what is waiting, then again each time the stream says so.
 * Driven against a stand-in `fetch`, so what is on the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";

const URL_ = "https://docchain.test";
const event = (seq: number) => ({
  seq,
  at: "2026-12-20T09:14:03Z",
  watch_id: "w-1",
  event: "entering",
  document_id: `d${seq}`,
  slug: `s${seq}`,
  n: 2,
});

function service(pulls: unknown[]) {
  const seen: { url: URL; method: string; body: unknown }[] = [];
  const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
    const url = new URL(String(input));
    seen.push({
      url,
      method: init.method ?? "GET",
      body: init.body ? JSON.parse(String(init.body)) : undefined,
    });
    if (url.pathname === "/v1/docchain/watches/stream") {
      return new Response(
        "event: sync\ndata: {}\n\nevent: sync\ndata: {}\n\n",
        { status: 200 },
      );
    }
    if (url.pathname === "/v1/docchain/watches")
      return new Response(JSON.stringify({ id: "w-1" }), { status: 201 });
    return new Response(
      JSON.stringify(pulls.shift() ?? { events: [], next: 99 }),
      { status: 200 },
    );
  }) as typeof fetch;
  return { seen, fetcher };
}

describe("watches", () => {
  it("are made as written", async () => {
    const { seen, fetcher } = service([]);
    await DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).watches.create({
      name: "High and open",
      notify: ["group:g-1", "field:owner"],
    });

    expect([seen[0].method, seen[0].url.pathname]).toEqual([
      "POST",
      "/v1/docchain/watches",
    ]);
    expect((seen[0].body as { notify: string[] }).notify).toEqual([
      "group:g-1",
      "field:owner",
    ]);
  });

  it("are followed: what waits, then again each time the stream says so", async () => {
    const { seen, fetcher } = service([
      { events: [event(1), event(2)], next: 2 },
      { events: [], next: 2 },
      { events: [event(3)], next: 5 },
      { events: [], next: 5 },
    ]);
    const batches: { seqs: number[]; next: number }[] = [];
    for await (const batch of DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).followWatches(0)) {
      batches.push({ seqs: batch.events.map((e) => e.seq), next: batch.next });
      if (batches.length === 2) break;
    }

    expect(batches).toEqual([
      { seqs: [1, 2], next: 2 },
      { seqs: [3], next: 5 },
    ]);
    const pulls = seen
      .filter((r) => r.url.pathname === "/v1/docchain/watches/events")
      .map((r) => r.url.searchParams.get("after"));
    // Stopped after the second batch: no pull is made that nobody reads.
    expect(pulls).toEqual(["0", "2", "2"]);
  });
});
