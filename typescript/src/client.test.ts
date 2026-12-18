/**
 * The client sends each call with the caller's token, retries a refused one once, and says no as the
 * service did. Driven against a stand-in `fetch`, so what is on the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";
import { Conflict, Invalid, NotAllowed, NotSignedIn, ServiceUnavailable } from "./errors.js";
import { InsideIgni } from "./tokens.js";

const URL_ = "https://docchain.test";

interface Seen {
  url: URL;
  method: string;
  headers: Record<string, string>;
  body: string | undefined;
}

function service(...answers: Response[]) {
  const seen: Seen[] = [];
  const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
    seen.push({
      url: new URL(String(input)),
      method: init.method ?? "GET",
      headers: (init.headers ?? {}) as Record<string, string>,
      body: init.body as string | undefined,
    });
    return answers.shift() ?? new Response("{}", { status: 200 });
  }) as typeof fetch;
  return { seen, fetcher };
}

const json = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });

describe("a call", () => {
  it("carries the token and reaches its path with its query", async () => {
    const { seen, fetcher } = service(json(200, { hits: [], available: true }));
    const client = DocChain.withToken(URL_, () => "token-1", { fetch: fetcher });

    const found = await client.graph.search({ q: "rollback", project_id: "p-1" });

    expect(found.hits).toEqual([]);
    expect(seen[0].headers.Authorization).toBe("Bearer token-1");
    expect(seen[0].url.pathname).toBe("/v1/docchain/shared/search");
    expect(Object.fromEntries(seen[0].url.searchParams)).toEqual({ q: "rollback", project_id: "p-1" });
  });

  it("encodes a path segment", async () => {
    const { seen, fetcher } = service(new Response(null, { status: 204 }));

    await DocChain.withToken(URL_, () => "t", { fetch: fetcher }).chain.delete("a/b c");

    expect(seen[0].url.pathname).toBe("/v1/docchain/shared/a%2Fb%20c");
    expect(seen[0].method).toBe("DELETE");
  });

  it("sends a body as JSON", async () => {
    const { seen, fetcher } = service(new Response(null, { status: 204 }));

    await DocChain.withToken(URL_, () => "t", { fetch: fetcher }).grantView("doc", { identity: "app:helpdesk" });

    expect(JSON.parse(seen[0].body!)).toEqual({ identity: "app:helpdesk" });
    expect(seen[0].headers["Content-Type"]).toBe("application/json");
  });

  it("answers a published page with its text", async () => {
    const { fetcher } = service(new Response("<p>hi</p>", { status: 200 }));

    expect(await DocChain.withToken(URL_, () => "t", { fetch: fetcher }).chain.page("doc")).toBe("<p>hi</p>");
  });
});

describe("a refused token", () => {
  it("is replaced once", async () => {
    const { seen, fetcher } = service(json(401, { detail: "expired" }), json(200, { people: [] }));
    let issued = 0;
    const client = new DocChain(URL_, { token: async () => `token-${++issued}` }, { fetch: fetcher });

    await client.colleagues();

    expect(seen.map((one) => one.headers.Authorization)).toEqual(["Bearer token-1", "Bearer token-2"]);
  });

  it("refused twice is not signed in", async () => {
    const { fetcher } = service(json(401, { detail: "no" }), json(401, { detail: "still no" }));

    await expect(DocChain.withToken(URL_, () => "t", { fetch: fetcher }).colleagues()).rejects.toBeInstanceOf(
      NotSignedIn,
    );
  });
});

describe("each refusal", () => {
  it.each([
    [403, NotAllowed],
    [404, NotAllowed],
    [409, Conflict],
    [422, Invalid],
    [503, ServiceUnavailable],
  ])("%i is its error", async (status, error) => {
    const { fetcher } = service(json(status, { detail: "why" }));

    const refused = DocChain.withToken(URL_, () => "t", { fetch: fetcher }).readProject("p-1");

    await expect(refused).rejects.toBeInstanceOf(error);
    await expect(refused).rejects.toMatchObject({ status, detail: "why" });
  });
});

describe("where the token comes from", () => {
  it("an identity is asked for a token for the service's URL", async () => {
    const { seen, fetcher } = service(json(200, { people: [] }));
    const audiences: string[] = [];
    const app = { tokenFor: async (audience: string) => (audiences.push(audience), "exchanged") };

    await DocChain.asApp(app, URL_, { fetch: fetcher }).colleagues();

    expect(audiences).toEqual([URL_]);
    expect(seen[0].headers.Authorization).toBe("Bearer exchanged");
  });

  it("inside igni, the door gives the token and names the service", async () => {
    const door = "http://127.0.0.1:7100/token";
    const seen: Seen[] = [];
    const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
      const headers = (init.headers ?? {}) as Record<string, string>;
      seen.push({ url: new URL(String(input)), method: init.method ?? "GET", headers, body: undefined });
      if (String(input) === door) {
        const token = headers[InsideIgni.REFRESH] === "1" ? "second" : "first";
        return json(200, { access_token: token, expires_in: 600, service_url: URL_ });
      }
      return headers.Authorization === "Bearer first" ? json(401, { detail: "expired" }) : json(200, { people: [] });
    }) as typeof fetch;
    const client = new DocChain(null, new InsideIgni(door, "door-secret", fetcher), { fetch: fetcher });

    await client.colleagues();

    const doorCalls = seen.filter((one) => one.url.href === door);
    const serviceCalls = seen.filter((one) => one.url.href !== door);
    expect(new Set(doorCalls.map((one) => one.headers.Authorization))).toEqual(new Set(["Bearer door-secret"]));
    expect(serviceCalls.map((one) => one.url.href)).toEqual([`${URL_}/v1/colleagues`, `${URL_}/v1/colleagues`]);
    expect(serviceCalls[1].headers.Authorization).toBe("Bearer second");
  });
});

describe("the comment stream", () => {
  it("yields each cursor", async () => {
    const stream = 'id: c-1\nevent: sync\ndata: {"cursor": "c-1"}\n\n: keepalive\n\nid: c-2\nevent: sync\ndata: {"cursor": "c-2"}\n\n';
    const { seen, fetcher } = service(new Response(stream, { status: 200 }));
    const client = DocChain.withToken(URL_, () => "t", { fetch: fetcher });

    const cursors: string[] = [];
    for await (const cursor of client.commentEvents("c-0")) cursors.push(cursor);

    expect(cursors).toEqual(["c-1", "c-2"]);
    expect(seen[0].headers["Last-Event-ID"]).toBe("c-0");
  });
});
