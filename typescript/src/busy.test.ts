/**
 * A graph busy with queries over everything says when to come back; a dashboard asks its queries as one.
 * Driven against a stand-in `fetch`, so what is on the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";
import { Busy } from "./errors.js";

const URL_ = "https://docchain.test";
const ANSWER = {
  columns: ["n"],
  rows: [{ n: 3 }],
  truncated: false,
  error: "",
  retry_after: null,
};
const busy = () =>
  new Response(JSON.stringify({ detail: "The graph is busy." }), {
    status: 429,
    headers: { "Retry-After": "0.05" },
  });

function service(...answers: Response[]) {
  const seen: { url: string; method: string; body: unknown }[] = [];
  const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
    seen.push({
      url: String(input),
      method: init.method ?? "GET",
      body: init.body ? JSON.parse(String(init.body)) : undefined,
    });
    return answers.shift() as Response;
  }) as typeof fetch;
  return { seen, fetcher };
}

const query = { cypher: "MATCH (a:Document) RETURN count(a) AS n" };

describe("a busy graph", () => {
  it("is asked again when it says", async () => {
    const { seen, fetcher } = service(
      busy(),
      new Response(JSON.stringify(ANSWER), { status: 200 }),
    );
    const answer = await DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).graph.cypher(query);

    expect(answer.rows).toEqual([{ n: 3 }]);
    expect(seen).toHaveLength(2);
  });

  it("still busy, is said with when to come back", async () => {
    const { fetcher } = service(busy(), busy(), busy(), busy());
    const asked = DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).graph.cypher(query);

    await expect(asked).rejects.toBeInstanceOf(Busy);
    await asked.catch((error: Busy) =>
      expect([error.status, error.retryAfter]).toEqual([429, 0.05]),
    );
  });
});

describe("a batch", () => {
  it("is one request and each answer comes back", async () => {
    const { seen, fetcher } = service(
      new Response(
        JSON.stringify({ answers: [ANSWER, { ...ANSWER, rows: [] }] }),
        { status: 200 },
      ),
    );
    const answers = await DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).graph.cypherMany({
      queries: [
        query,
        {
          cypher: "MATCH (a:Risk {state: $s}) RETURN a.name AS name",
          parameters: { s: "open" },
        },
      ],
      project_id: "p-1",
    });

    expect(seen).toHaveLength(1);
    expect([seen[0].method, new URL(seen[0].url).pathname]).toEqual([
      "POST",
      "/v1/docchain/graph/cypher/many",
    ]);
    expect(answers.answers.map((a) => a.rows)).toEqual([[{ n: 3 }], []]);
  });
});
