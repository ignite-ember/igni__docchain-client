/**
 * DocChain, from your own code: every call of the client API, as a person, an app or one of its spaces.
 *
 *     const dc = DocChain.asApp(app, "https://docchain.example.com");
 *     const found = await dc.graph.search({ q: "rollback", project_id: project });
 *     const rows = await dc.graph.cypher({ cypher: "MATCH (d:Document) WHERE d.name = $name RETURN d", parameters: { name: "Runbook" } });
 *
 * The calls are generated from the service's own description (`api.ts`).
 * This adds where the token comes from, the one retry after a refused
 * token, the errors and the comment stream.
 */

import { DocChainApi } from "./api.js";
import { errorFor } from "./errors.js";
import { exchanged, InsideIgni, supplied, type ExchangesTokens, type TokenSource } from "./tokens.js";

export interface ClientOptions {
  /** The `fetch` to call with; the global one by default. */
  fetch?: typeof fetch;
}

/** One caller's way into one DocChain service. */
export class DocChain extends DocChainApi {
  private url: string | null;
  private readonly fetcher: typeof fetch;

  constructor(url: string | null, private readonly tokens: TokenSource, options: ClientOptions = {}) {
    super((method, path, call) => this.send(method, path, call));
    this.url = url ? url.replace(/\/+$/, "") : null;
    this.fetcher = options.fetch ?? fetch;
  }

  /** As an app acting as itself: igni-client's `App`. */
  static asApp(app: ExchangesTokens, url: string, options?: ClientOptions): DocChain {
    return new DocChain(url, exchanged(app, url), options);
  }

  /** As one of an app's spaces, which DocChain treats as its app: igni-client's `Space`. */
  static asSpace(space: ExchangesTokens, url: string, options?: ClientOptions): DocChain {
    return new DocChain(url, exchanged(space, url), options);
  }

  /** As a person: igni-client's `Person` (a session) or `ApiKey`. */
  static asPerson(person: ExchangesTokens, url: string, options?: ClientOptions): DocChain {
    return new DocChain(url, exchanged(person, url), options);
  }

  /** With the token igni gives an extension or a VM; the URL is the one igni names, unless given. */
  static insideIgni(url: string | null = null, options: ClientOptions = {}): DocChain {
    return new DocChain(url, new InsideIgni(undefined, undefined, options.fetch ?? fetch), options);
  }

  /** With a token from `supply`, called before each call. */
  static withToken(url: string, supply: () => string | Promise<string>, options?: ClientOptions): DocChain {
    return new DocChain(url, supplied(supply), options);
  }

  /** The service's URL. */
  async baseUrl(): Promise<string> {
    if (this.url === null) {
      if (!(this.tokens instanceof InsideIgni)) throw new Error("the client needs the service URL");
      this.url = (await this.tokens.serviceUrl()).replace(/\/+$/, "");
    }
    return this.url;
  }

  /** Each cursor the comment stream announces; answer it with `syncComments({ since: cursor })`. */
  async *commentEvents(since = ""): AsyncGenerator<string> {
    for (const fresh of [false, true]) {
      const headers: Record<string, string> = {
        Authorization: `Bearer ${await this.tokens.token(fresh)}`,
        Accept: "text/event-stream",
      };
      if (since) headers["Last-Event-ID"] = since;
      const response = await this.fetcher(`${await this.baseUrl()}/v1/docchain/comments/stream`, { headers });
      if (response.status === 401 && !fresh) continue;
      if (!response.ok) throw errorFor(response.status, await detailOf(response));
      const reader = response.body!.pipeThrough(new TextDecoderStream()).getReader();
      let buffer = "";
      for (;;) {
        const { value, done } = await reader.read();
        if (done) return;
        buffer += value;
        let end: number;
        while ((end = buffer.indexOf("\n")) >= 0) {
          const line = buffer.slice(0, end).trimEnd();
          buffer = buffer.slice(end + 1);
          if (line.startsWith("data:")) yield String(JSON.parse(line.slice(5).trim()).cursor ?? "");
        }
      }
    }
  }

  private async send<T>(
    method: string,
    path: string,
    call: { query?: Record<string, unknown>; body?: unknown; kind?: "json" | "text" | "none" },
  ): Promise<T> {
    const url = new URL(`${await this.baseUrl()}${path}`);
    for (const [name, value] of Object.entries(call.query ?? {})) {
      if (value !== undefined && value !== null) url.searchParams.set(name, String(value));
    }
    const attempt = async (fresh: boolean) =>
      this.fetcher(url, {
        method,
        headers: {
          Authorization: `Bearer ${await this.tokens.token(fresh)}`,
          ...(call.body === undefined ? {} : { "Content-Type": "application/json" }),
        },
        body: call.body === undefined ? undefined : JSON.stringify(call.body),
      });
    let response = await attempt(false);
    if (response.status === 401) response = await attempt(true);
    if (!response.ok) throw errorFor(response.status, await detailOf(response));
    if (call.kind === "none" || response.status === 204) return undefined as T;
    if (call.kind === "text") return (await response.text()) as T;
    return (await response.json()) as T;
  }
}

async function detailOf(response: Response): Promise<string> {
  const text = await response.text();
  try {
    const detail = JSON.parse(text).detail;
    return typeof detail === "string" ? detail : JSON.stringify(detail);
  } catch {
    return text.slice(0, 500);
  }
}
