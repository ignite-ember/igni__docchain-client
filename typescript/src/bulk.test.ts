/**
 * Bulk calls: many documents in one request, on the wire as the service takes them (`docs/BULK.md` in DocChain).
 * Driven against a stand-in `fetch`, so what is on the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";

const URL_ = "https://docchain.test";

function service(answer: unknown) {
  const seen: {
    url: string;
    method: string;
    body: unknown;
    headers: Record<string, string>;
  }[] = [];
  const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
    seen.push({
      url: String(input),
      method: init.method ?? "GET",
      body: init.body ? JSON.parse(String(init.body)) : undefined,
      headers: (init.headers ?? {}) as Record<string, string>,
    });
    return new Response(JSON.stringify(answer), { status: 200 });
  }) as typeof fetch;
  return { seen, fetcher };
}

describe("bulk", () => {
  it("publishes documents into their project in one request", async () => {
    const { seen, fetcher } = service({
      documents: [{ doc_id: "a", slug: "s-a", n: 1 }],
    });
    const done = await DocChain.withToken(URL_, () => "t", {
      fetch: fetcher,
    }).bulkDocuments("p-1", {
      documents: [{ doc_id: "a", title: "A", content: "# A\n" }],
    });

    expect(seen).toHaveLength(1);
    expect(seen[0].method).toBe("POST");
    expect(new URL(seen[0].url).pathname).toBe(
      "/v1/docchain/projects/p-1/bulk/documents",
    );
    expect(done.documents[0].slug).toBe("s-a");
  });

  it("writes versions, access and deletes in one request each", async () => {
    const cases: [string, string, string, unknown, unknown][] = [
      [
        "bulkVersions",
        "POST",
        "/v1/docchain/bulk/versions",
        { versions: [{ slug: "s", base_n: 1, content: "x" }] },
        { versions: [] },
      ],
      [
        "bulkAccess",
        "PUT",
        "/v1/docchain/bulk/access",
        { documents: [{ slug: "s", readers: ["bob@acme.test"] }] },
        { slugs: ["s"] },
      ],
      [
        "bulkDelete",
        "POST",
        "/v1/docchain/bulk/delete",
        { slugs: ["s"] },
        { slugs: ["s"] },
      ],
    ];
    for (const [name, method, path, body, answer] of cases) {
      const { seen, fetcher } = service(answer);
      const docChain = DocChain.withToken(URL_, () => "t", {
        fetch: fetcher,
      }) as unknown as Record<string, (b: unknown) => Promise<unknown>>;

      await docChain[name](body);

      expect(seen).toHaveLength(1);
      expect([seen[0].method, new URL(seen[0].url).pathname]).toEqual([
        method,
        path,
      ]);
    }
  });

  it("says eventual on a bulk write of an eventual view", async () => {
    const { seen, fetcher } = service({ slugs: ["s"] });
    await DocChain.withToken(URL_, () => "t", { fetch: fetcher })
      .withConsistency("eventual")
      .bulkDelete({ slugs: ["s"] });

    expect(seen[0].headers["X-DocChain-Consistency"]).toBe("eventual");
  });
});
