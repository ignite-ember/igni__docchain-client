/**
 * Consistency: a write is strong unless asked to be eventual, and the client reads its own eventual writes.
 * Driven against a stand-in `fetch`, so what is on the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";
import { ServiceUnavailable } from "./errors.js";

const URL_ = "https://docchain.test";
const VERSIONS = { versions: [], head_n: 0 };

function service(...answers: Response[]) {
  const seen: Record<string, string>[] = [];
  const fetcher = (async (_input: RequestInfo | URL, init: RequestInit = {}) => {
    seen.push((init.headers ?? {}) as Record<string, string>);
    return answers.shift() ?? new Response("{}", { status: 200 });
  }) as typeof fetch;
  return { seen, fetcher };
}

const written = (seq?: number) =>
  new Response(JSON.stringify({ writers: ["cy@acme.test"] }), {
    status: 200,
    headers: seq ? { "X-DocChain-Seq": String(seq) } : {},
  });
const versions = () => new Response(JSON.stringify(VERSIONS), { status: 200 });
const grant = { writers: ["cy@acme.test"] };

describe("consistency", () => {
  it("is strong unless asked", async () => {
    const { seen, fetcher } = service(written());
    await DocChain.withToken(URL_, () => "t", { fetch: fetcher }).chain.setWriters("plan", grant);

    expect(seen[0]["X-DocChain-Consistency"]).toBeUndefined();
  });

  it("says eventual on every write of an eventual view, and its reads wait for the newest change", async () => {
    const { seen, fetcher } = service(written(41), written(42), versions());
    const docChain = DocChain.withToken(URL_, () => "t", { fetch: fetcher });
    const bulk = docChain.withConsistency("eventual");

    await bulk.chain.setWriters("plan", grant);
    await bulk.chain.setWriters("plan", grant);
    await docChain.chain.read("plan");

    expect([seen[0]["X-DocChain-Consistency"], seen[1]["X-DocChain-Consistency"]]).toEqual(["eventual", "eventual"]);
    expect(seen[2]["X-DocChain-Consistency"]).toBeUndefined();
    expect(seen[2]["X-DocChain-After"]).toBe("42");
    expect([docChain.lastChange, bulk.lastChange, docChain.consistency]).toEqual([42, 42, "strong"]);
  });

  it("does not wait when nothing eventual was written, or when told not to", async () => {
    const first = service(written(), versions());
    const docChain = DocChain.withToken(URL_, () => "t", { fetch: first.fetcher });
    await docChain.chain.setWriters("plan", grant);
    await docChain.chain.read("plan");
    const second = service(written(7), versions());
    const free = DocChain.withToken(URL_, () => "t", { fetch: second.fetcher, consistency: "eventual", readsWait: false });
    await free.chain.setWriters("plan", grant);
    await free.chain.read("plan");

    expect(first.seen[1]["X-DocChain-After"]).toBeUndefined();
    expect(second.seen[1]["X-DocChain-After"]).toBeUndefined();
  });

  it("comes back when the graph is behind, then gives up", async () => {
    const behind = () =>
      new Response(JSON.stringify({ detail: "Change 7 is not in the graph yet." }), {
        status: 503,
        headers: { "Retry-After": "0" },
      });
    const ok = service(written(7), behind(), versions());
    const docChain = DocChain.withToken(URL_, () => "t", { fetch: ok.fetcher, consistency: "eventual" });
    await docChain.chain.setWriters("plan", grant);
    await docChain.chain.read("plan");
    const stuck = service(written(8), behind(), behind(), behind(), behind());
    const late = DocChain.withToken(URL_, () => "t", { fetch: stuck.fetcher, consistency: "eventual" });
    await late.chain.setWriters("plan", grant);

    expect(ok.seen).toHaveLength(3);
    await expect(late.chain.read("plan")).rejects.toBeInstanceOf(ServiceUnavailable);
    expect(stuck.seen).toHaveLength(5);
  });

  it("is only strong or eventual", () => {
    expect(() => DocChain.withToken(URL_, () => "t", { consistency: "quick" as never })).toThrow("'strong' or 'eventual'");
  });
});
