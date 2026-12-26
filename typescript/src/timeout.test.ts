/**
 * A read you write yourself runs for the client's `timeout` (10 s unless set) unless it says its own; `null` runs it
 * for as long as it takes. The client gives up a little past it, so a service that never answers is an error, not a
 * wait for ever. An answer that streams is `Lines`. Driven against a stand-in `fetch`.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";
import { Busy, Invalid, ServiceUnavailable } from "./errors.js";

const URL_ = "https://docchain.test";

interface Seen {
  url: URL;
  headers: Record<string, string>;
  body: Record<string, unknown> | undefined;
  signal: AbortSignal | undefined;
}

function service(...answers: (Response | Error)[]) {
  const seen: Seen[] = [];
  const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
    seen.push({
      url: new URL(String(input)),
      headers: (init.headers ?? {}) as Record<string, string>,
      body: init.body === undefined ? undefined : JSON.parse(init.body as string),
      signal: init.signal ?? undefined,
    });
    const answer = answers.shift() ?? lines({ columns: [] }, { rows: 0 });
    if (answer instanceof Error) throw answer;
    return answer;
  }) as typeof fetch;
  return { seen, fetcher };
}

const json = (status: number, body: unknown, headers: Record<string, string> = {}) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...headers } });
const lines = (...values: unknown[]) => new Response(values.map((v) => JSON.stringify(v)).join("\n") + "\n");
const client = (fetcher: typeof fetch, timeout?: number | null) =>
  DocChain.withToken(URL_, () => "token-1", timeout === undefined ? { fetch: fetcher } : { fetch: fetcher, timeout });

describe("the client's timeout", () => {
  it("is ten seconds for a read that says none, waited for a little longer", async () => {
    const { seen, fetcher } = service(json(200, { columns: [], rows: [] }));

    await client(fetcher).graph.cypher({ cypher: "RETURN 1" });

    expect(seen[0].body?.timeout).toBe(10);
    expect(seen[0].signal).toBeInstanceOf(AbortSignal);
  });

  it("may be the client's own, or none", async () => {
    const own = service(json(200, {}));
    const none = service(json(200, {}));

    await client(own.fetcher, 60).graph.cypher({ cypher: "RETURN 1" });
    await client(none.fetcher, null).graph.cypher({ cypher: "RETURN 1" });

    expect(own.seen[0].body?.timeout).toBe(60);
    expect(none.seen[0].body?.timeout).toBeNull();
    expect(none.seen[0].signal).toBeUndefined();
  });

  it("is taken by every read you write", async () => {
    const { seen, fetcher } = service(json(200, {}), json(200, {}), json(200, {}));
    const docChain = client(fetcher, 7);

    await docChain.graph.cypherMany({ queries: [{ cypher: "RETURN 1" }] });
    await docChain.graph.runQuery("p-1", "high", {});
    await docChain.graph.runQueries("p-1", { queries: [{ name: "high" }] });
    await docChain.sql.query({ sql: "SELECT 1" }).all();
    await docChain.graph.cypherStream({ cypher: "RETURN 1" }).all();

    expect(seen.map((s) => s.body?.timeout)).toEqual([7, 7, 7, 7, 7]);
  });

  it("is kept by the client's views, and sent by no other call", async () => {
    const { seen, fetcher } = service(json(200, {}), json(200, {}), json(200, { hits: [], available: true }));
    const docChain = client(fetcher, 3);

    await docChain.withConsistency("eventual").graph.cypher({ cypher: "RETURN 1" });
    await docChain.actingFor("u-1").graph.cypher({ cypher: "RETURN 1" });
    await docChain.graph.search({ q: "x", project_id: "p-1" });

    expect(seen.map((s) => s.body?.timeout)).toEqual([3, 3, undefined]);
    expect(seen[2].signal).toBeUndefined();
  });
});

describe("one read's own timeout", () => {
  it("is sent as it says, none included", async () => {
    const { seen, fetcher } = service(json(200, {}), json(200, {}));
    const docChain = client(fetcher, 60);

    await docChain.graph.cypher({ cypher: "RETURN 1", timeout: 2 });
    await docChain.graph.cypher({ cypher: "RETURN 1", timeout: null });

    expect(seen[0].body?.timeout).toBe(2);
    expect(seen[1].body?.timeout).toBeNull();
    expect(seen[1].signal).toBeUndefined();
  });

  it("leaves the query given as it was", async () => {
    const { fetcher } = service(json(200, {}));
    const query = { cypher: "RETURN 1" };

    await client(fetcher).graph.cypher(query);

    expect("timeout" in query).toBe(false);
  });
});

describe("no answer in time", () => {
  it("is unavailable, for a read and for one that streams", async () => {
    const quiet = () => new DOMException("quiet", "TimeoutError");
    const { fetcher } = service(quiet(), quiet());
    const docChain = client(fetcher, 2);

    await expect(docChain.graph.cypher({ cypher: "RETURN 1" })).rejects.toThrow(ServiceUnavailable);
    await expect(docChain.sql.query({ sql: "SELECT 1" }).all()).rejects.toThrow(/within 7 seconds/);
  });
});

describe("an answer that streams", () => {
  it("gives each row as its columns, then how many", async () => {
    const { seen, fetcher } = service(lines({ columns: ["title", "n"] }, ["Fire", 1], ["Hail", 2], { rows: 2 }));

    const answer = client(fetcher).sql.query({ sql: "SELECT title, n FROM bi.documents" });
    const rows = [];
    for await (const row of answer) rows.push(row);

    expect(rows).toEqual([{ title: "Fire", n: 1 }, { title: "Hail", n: 2 }]);
    expect([answer.columns, answer.count, answer.truncated]).toEqual([["title", "n"], 2, false]);
    expect(seen[0].headers.Accept).toBe("application/x-ndjson");
    expect(seen[0].url.pathname).toBe("/v1/docchain/sql");
  });

  it("collects them with all, says when max_rows cut them, and is read once", async () => {
    const { seen, fetcher } = service(lines({ columns: ["id"] }, ["a"], { rows: 1, truncated: true }));
    const answer = client(fetcher).graph.cypherStream({ cypher: "MATCH (d) RETURN d.id AS id" });

    expect(seen).toEqual([]);
    expect(await answer.all()).toEqual([{ id: "a" }]);
    expect(answer.truncated).toBe(true);
    await expect(answer.all()).rejects.toThrow(/read once/);
  });

  it("throws a failure after rows left once they are given, and a refusal before the first line", async () => {
    const { fetcher } = service(
      lines({ columns: ["n"] }, [1], { rows: 1, error: "The query ran for longer than 2 s." }),
      json(400, { detail: "Only SELECT." }),
    );
    const docChain = client(fetcher);
    const given: unknown[] = [];

    await expect(
      (async () => {
        for await (const row of docChain.sql.query({ sql: "SELECT n" })) given.push(row);
      })(),
    ).rejects.toThrow(Invalid);
    await expect(docChain.sql.query({ sql: "DELETE FROM x" }).all()).rejects.toThrow("Only SELECT.");
    expect(given).toEqual([{ n: 1 }]);
  });

  it("is asked again while the graph says it is busy, then throws", async () => {
    const busy = () => json(429, { detail: "busy" }, { "Retry-After": "0" });
    const once = service(busy(), lines({ columns: [] }, { rows: 0 }));
    const always = service(busy(), busy(), busy(), busy(), busy());

    await client(once.fetcher).sql.query({ sql: "SELECT 1" }).all();
    await expect(client(always.fetcher).sql.query({ sql: "SELECT 1" }).all()).rejects.toThrow(Busy);
    expect(once.seen).toHaveLength(2);
  });
});
