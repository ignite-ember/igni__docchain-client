/**
 * A page asks its SQL statements as one read (`sql.queryMany`): one request, each statement's answer in the order
 * asked, one refused saying why in its own answer, and a busy service asked again when it says.
 * Driven against a stand-in `fetch`, so what is on the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";

const URL_ = "https://docchain.test";
const ANSWER = {
  columns: ["title", "impact"],
  rows: [["Fire", 2]],
  truncated: false,
  error: "",
};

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

const batch = {
  queries: [
    { sql: "SELECT title, impact FROM risks ORDER BY title" },
    {
      sql: "SELECT title FROM risks WHERE impact > :least",
      parameters: { least: 3 },
    },
  ],
  project_id: "p-1",
  max_rows: 100,
};

describe("a page's SQL", () => {
  it("is one request and each answer comes back in order", async () => {
    const refused = {
      ...ANSWER,
      columns: [],
      rows: [],
      error: "Only one SELECT is read.",
    };
    const { seen, fetcher } = service(
      new Response(JSON.stringify({ answers: [ANSWER, refused] }), {
        status: 200,
      }),
    );
    const answers = await DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).sql.queryMany(batch);

    expect(seen).toHaveLength(1);
    expect([seen[0].method, new URL(seen[0].url).pathname]).toEqual([
      "POST",
      "/v1/docchain/sql/many",
    ]);
    expect(seen[0].body).toMatchObject({ project_id: "p-1", max_rows: 100 });
    expect(answers.answers.map((a) => a.rows)).toEqual([[["Fire", 2]], []]);
    expect(answers.answers[1].error).toBe("Only one SELECT is read.");
  });

  it("busy, is asked again when it says", async () => {
    const busy = new Response(JSON.stringify({ detail: "Too many reads." }), {
      status: 429,
      headers: { "Retry-After": "0.05" },
    });
    const { seen, fetcher } = service(
      busy,
      new Response(JSON.stringify({ answers: [ANSWER, ANSWER] }), {
        status: 200,
      }),
    );
    const answers = await DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).sql.queryMany(batch);

    expect(seen).toHaveLength(2);
    expect(answers.answers).toHaveLength(2);
  });
});
