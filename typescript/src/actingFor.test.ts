/**
 * An app's client acting for somebody says so on every call, and the client it came from does not.
 * Driven against a stand-in `fetch`, so what is on the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";

const URL_ = "https://docchain.test";
const ACTING_FOR = "X-DocChain-Acting-For";

function service() {
  const seen: Record<string, string>[] = [];
  const fetcher = (async (_input: RequestInfo | URL, init: RequestInit = {}) => {
    seen.push((init.headers ?? {}) as Record<string, string>);
    return new Response(JSON.stringify({ writers: [], versions: [], head_n: 0 }), { status: 200 });
  }) as typeof fetch;
  return { seen, fetcher };
}

describe("acting for", () => {
  it("is said on every call of the view, and never by the client it came from", async () => {
    const { seen, fetcher } = service();
    const docChain = DocChain.withToken(URL_, () => "t", { fetch: fetcher });
    const forAda = docChain.actingFor("u_ada");

    await forAda.chain.setWriters("plan", { writers: [] });
    await forAda.chain.read("plan");
    await docChain.chain.setWriters("plan", { writers: [] });

    expect([seen[0][ACTING_FOR], seen[1][ACTING_FOR], seen[2][ACTING_FOR]]).toEqual(["u_ada", "u_ada", undefined]);
  });

  it("keeps the client's consistency, and an eventual view keeps whom it acts for", async () => {
    const { seen, fetcher } = service();
    const forAda = DocChain.withToken(URL_, () => "t", { fetch: fetcher, consistency: "eventual" }).actingFor("u_ada");

    await forAda.chain.setWriters("plan", { writers: [] });
    await forAda.withConsistency("strong").chain.setWriters("plan", { writers: [] });

    expect([seen[0]["X-DocChain-Consistency"], seen[0][ACTING_FOR]]).toEqual(["eventual", "u_ada"]);
    expect([seen[1]["X-DocChain-Consistency"], seen[1][ACTING_FOR]]).toEqual([undefined, "u_ada"]);
  });
});
