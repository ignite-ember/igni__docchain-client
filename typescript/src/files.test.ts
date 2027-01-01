/** A document's files: announced, sent, and read through a link that carries no token. */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";
import { Conflict } from "./errors.js";

const LINK = "https://files.docchain.test/v1/docchain/files/once";

function service(refusals: Record<string, Response> = {}) {
  const seen: { url: string; method: string; body: RequestInit["body"]; headers: Record<string, string> }[] = [];
  let tokens = 0;
  const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
    const url = String(input);
    seen.push({
      url,
      method: init.method ?? "GET",
      body: init.body,
      headers: (init.headers ?? {}) as Record<string, string>,
    });
    const last = url.split("/").at(-1)!;
    if (refusals[last]) {
      const refused = refusals[last];
      delete refusals[last];
      return refused;
    }
    if (last === "link") return Response.json({ url: LINK });
    if (last === "once") return new Response("hello");
    return Response.json({ id: "f-1", name: "a.txt" });
  }) as typeof fetch;
  return { seen, client: DocChain.withToken("https://docchain.test", () => `t-${++tokens}`, { fetch: fetcher }) };
}

describe("files", () => {
  it("announces a file, then sends its bytes as they are", async () => {
    const { seen, client } = service();
    const file = new File(["hello"], "a.txt", { type: "text/plain" });

    const kept = await client.files.add("s-1", file, { about: "cy@acme.test" });

    expect(seen.map((s) => `${s.method} ${new URL(s.url).pathname}`)).toEqual([
      "POST /v1/docchain/shared/s-1/files",
      "PUT /v1/docchain/shared/s-1/files/f-1/content",
    ]);
    expect(JSON.parse(String(seen[0].body))).toEqual({
      name: "a.txt",
      content_type: "text/plain",
      size: 5,
      about: "cy@acme.test",
    });
    expect(seen[1].body).toBe(file);
    expect(seen[1].headers["Content-Type"]).toBe("application/octet-stream");
    expect(kept.id).toBe("f-1");
  });

  it("sends it again with a fresh token when the first is refused", async () => {
    const { seen, client } = service({ content: new Response(null, { status: 401 }) });
    const bytes = new TextEncoder().encode("hello");

    await client.files.add("s-1", bytes, { name: "a.txt" });

    expect(seen.slice(1).map((s) => s.body)).toEqual([bytes, bytes]);
    expect(seen[1].headers.Authorization).not.toBe(seen[2].headers.Authorization);
  });

  it("needs a name for bytes", async () => {
    const { seen, client } = service();

    await expect(client.files.add("s-1", new Uint8Array(1))).rejects.toThrow("needs a name");
    expect(seen).toEqual([]);
  });

  it("keeps what the service said when it refuses", async () => {
    const { client } = service({ files: Response.json({ detail: "No file store." }, { status: 409 }) });

    await expect(client.files.add("s-1", new Uint8Array(1), { name: "a" })).rejects.toThrow(Conflict);
  });

  it("reads one through its link, without the token", async () => {
    const { seen, client } = service();

    expect(await (await client.files.read("s-1", "f-1")).text()).toBe("hello");

    expect(seen[0].url).toBe("https://docchain.test/v1/docchain/shared/s-1/files/f-1/link");
    expect(seen[1]).toMatchObject({ url: LINK, headers: {} });
  });
});
