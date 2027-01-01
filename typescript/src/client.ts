/**
 * DocChain, from your own code: every call of the client API, as a person, an app or one of its spaces.
 *
 *     const docChain = DocChain.asApp(app, "https://docchain.example.com");
 *     const found = await docChain.graph.search({ q: "rollback", project_id: project });
 *     const rows = await docChain.graph.cypher({ cypher: "MATCH (d:Document) WHERE d.name = $name RETURN d", parameters: { name: "Runbook" } });
 *     for await (const row of docChain.sql.query({ sql: "SELECT title FROM bi.documents" })) console.log(row.title);
 *
 * A read you write yourself (Cypher, SQL, a saved query) runs for 10 seconds at most unless you say otherwise: for
 * the client, `DocChain.asApp(app, url, { timeout: 60 })`, or for one read, `{ cypher, timeout: 60 }`; `timeout:
 * null` there runs it for as long as it takes. The service stops a read at its timeout and says so.
 *
 * Writes are strong unless asked otherwise: in the graph before their answer. A bulk load can be eventual,
 * and the client's reads still see its own writes (they wait for the newest change it was given):
 *
 *     const bulk = docChain.withConsistency("eventual");
 *     for (const page of pages) await bulk.chain.start(page);
 *     const found = await docChain.projectDocuments(project); // waits until the load is in the graph
 *
 * The calls are generated from the service's own description (`api.ts`).
 * This adds where the token comes from, the one retry after a refused
 * token, the errors, consistency and the comment stream.
 */

import { DocChainApi } from "./api.js";
import { Files } from "./files.js";
import type { WatchEventsView } from "./models.js";
import { errorFor, ServiceUnavailable } from "./errors.js";
import { Lines } from "./lines.js";
import { exchanged, InsideIgni, supplied, type ExchangesTokens, type TokenSource } from "./tokens.js";

/** How a write reaches the graph: `strong`, in it before its answer; `eventual`, a moment after (bulk loads). */
export type Consistency = "strong" | "eventual";

export interface ClientOptions {
  /** The `fetch` to call with; the global one by default. */
  fetch?: typeof fetch;
  /** How its writes reach the graph; `strong` by default. */
  consistency?: Consistency;
  /** Whether its reads wait for its own eventual writes; on by default. */
  readsWait?: boolean;
  /** Whom an app says it acts for, recorded beside it on what it writes (`actingFor`). */
  actingFor?: string;
  /** Seconds a read you write yourself may run when it does not say; 10 by default, `null`: as long as it takes. */
  timeout?: number | null;
}

/** How many times a read waiting for the graph comes back before it gives up. */
const CATCH_UP_TRIES = 3;
/** Seconds a read you write yourself may run when neither it nor the client says. */
export const TIMEOUT = 10;
/** Seconds the client waits past a read's timeout: the service's own answer that it stopped comes first. */
export const TIMEOUT_MARGIN = 5;

type Sent = { query?: Record<string, unknown>; body?: unknown; raw?: Blob | Uint8Array<ArrayBuffer>; kind?: "json" | "text" | "none" | "lines"; timed?: boolean };

/** The newest change an eventual write of this client was given; shared by its views (`withConsistency`). */
export class Changes {
  newest = 0;

  saw(seq: string | null): void {
    if (seq && /^\d+$/.test(seq.trim())) this.newest = Math.max(this.newest, Number(seq));
  }
}

/** One caller's way into one DocChain service. */
export class DocChain extends DocChainApi {
  private url: string | null;
  private readonly fetcher: typeof fetch;
  readonly consistency: Consistency;
  private readonly readsWait: boolean;
  private readonly changes: Changes;
  override readonly files: Files;

  constructor(
    url: string | null,
    private readonly tokens: TokenSource,
    private readonly options: ClientOptions = {},
    changes?: Changes,
  ) {
    super(((method: string, path: string, call: Sent) =>
      call.kind === "lines" ? new Lines(() => this.open(method, path, call)) : this.send(method, path, call)) as never);
    this.url = url ? url.replace(/\/+$/, "") : null;
    this.fetcher = options.fetch ?? fetch;
    this.consistency = options.consistency ?? "strong";
    if (this.consistency !== "strong" && this.consistency !== "eventual") {
      throw new Error(`consistency is 'strong' or 'eventual', not '${String(this.consistency)}'`);
    }
    this.readsWait = options.readsWait ?? true;
    this.changes = changes ?? new Changes();
    this.files = new Files(
      ((method: string, path: string, call: Sent) => this.send(method, path, call)) as never,
      (path, content) => this.send("PUT", path, { raw: content }),
      (url) => this.fetched(url),
    );
  }

  /** This client, its writes `consistency`: the same token and the changes it has been given. */
  withConsistency(consistency: Consistency): DocChain {
    return new DocChain(this.url, this.tokens, { ...this.options, consistency }, this.changes);
  }

  /** This app's client acting for `person` (a user id, or its own id for its end user): DocChain records them beside
   * the app, in the hash, on each version and decision it writes. It changes nothing the app may do. */
  actingFor(person: string): DocChain {
    return new DocChain(this.url, this.tokens, { ...this.options, actingFor: person }, this.changes);
  }

  /** The newest change an eventual write of this client was given (0: none); its reads wait for it. */
  get lastChange(): number {
    return this.changes.newest;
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

  /**
   * Each batch of events that tells you, as they come: whatever is waiting first, then again each time the watch
   * stream says there may be more. Save each batch's `next`, and start from it after a restart. Runs until you stop
   * iterating; a closed stream is reconnected, and loses nothing, since the cursor decides what you read.
   */
  async *followWatches(after = 0): AsyncGenerator<WatchEventsView> {
    let cursor = after;
    for (;;) {
      for await (const _ of this.watchNudges()) {
        for (;;) {
          const batch = await this.watches.events({ after: cursor });
          const moved = batch.next !== cursor;
          cursor = batch.next;
          if (batch.events.length) yield batch;
          if (!moved) break;
        }
      }
    }
  }

  private async *watchNudges(): AsyncGenerator<void> {
    for (const fresh of [false, true]) {
      const headers = { Authorization: `Bearer ${await this.tokens.token(fresh)}`, Accept: "text/event-stream" };
      const response = await this.fetcher(`${await this.baseUrl()}/v1/docchain/watches/stream`, { headers });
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
          const line = buffer.slice(0, end).trim();
          buffer = buffer.slice(end + 1);
          if (line === "event: sync") yield;
        }
      }
    }
  }

  private consistencyHeaders(method: string): Record<string, string> {
    if (method.toUpperCase() === "GET" || method.toUpperCase() === "HEAD") {
      return this.readsWait && this.changes.newest ? { "X-DocChain-After": String(this.changes.newest) } : {};
    }
    return this.consistency === "eventual" ? { "X-DocChain-Consistency": "eventual" } : {};
  }

  /** `call`'s body with this client's timeout when it is a read that says none, and the signal that gives up
   * waiting a little past the read's timeout (none: as long as it takes). */
  private limited(call: Sent): { body: unknown; signal?: AbortSignal; waited?: number } {
    if (!call.timed || call.body === null || typeof call.body !== "object") return { body: call.body };
    const given = call.body as Record<string, unknown>;
    const body = "timeout" in given ? given : { ...given, timeout: this.options.timeout === undefined ? TIMEOUT : this.options.timeout };
    const limit = body.timeout as number | null;
    if (limit === null) return { body };
    const waited = limit + TIMEOUT_MARGIN;
    return { body, signal: AbortSignal.timeout(waited * 1000), waited };
  }

  /** The answer of a call that streams, its refusal before the first line thrown: asked again once with a fresh
   * token, and while the graph says it is busy, as `send` does. */
  private async open(method: string, path: string, call: Sent): Promise<Response> {
    return this.answer(method, path, call, { Accept: "application/x-ndjson" });
  }

  /** What a link of the service's answers. The link is the permission: no token goes with it. */
  private async fetched(url: string): Promise<Response> {
    const response = await this.fetcher(url);
    if (!response.ok) throw errorFor(response.status, await detailOf(response), retryAfter(response));
    return response;
  }

  private async send<T>(method: string, path: string, call: Sent): Promise<T> {
    const response = await this.answer(method, path, call, {});
    if (call.kind === "none" || response.status === 204) return undefined as T;
    if (call.kind === "text") return (await response.text()) as T;
    return (await response.json()) as T;
  }

  private async answer(method: string, path: string, call: Sent, accept: Record<string, string>): Promise<Response> {
    const { body, signal, waited } = this.limited(call);
    try {
      return await this.asked(method, path, { ...call, body }, accept, signal);
    } catch (error) {
      if (error instanceof DOMException && (error.name === "TimeoutError" || error.name === "AbortError")) {
        throw new ServiceUnavailable(504, `No answer within ${waited} seconds: the service or its graph may be down.`);
      }
      throw error;
    }
  }

  private async asked(
    method: string,
    path: string,
    call: Sent,
    accept: Record<string, string>,
    signal: AbortSignal | undefined,
  ): Promise<Response> {
    const url = new URL(`${await this.baseUrl()}${path}`);
    for (const [name, value] of Object.entries(call.query ?? {})) {
      if (value !== undefined && value !== null) url.searchParams.set(name, String(value));
    }
    const extra: Record<string, string> = this.consistencyHeaders(method);
    if (this.options.actingFor) extra["X-DocChain-Acting-For"] = this.options.actingFor;
    const attempt = async (fresh: boolean) =>
      this.fetcher(url, {
        method,
        headers: {
          Authorization: `Bearer ${await this.tokens.token(fresh)}`,
          ...(call.raw !== undefined
            ? { "Content-Type": "application/octet-stream" }
            : call.body === undefined
              ? {}
              : { "Content-Type": "application/json" }),
          ...extra,
          ...accept,
        },
        body: call.raw ?? (call.body === undefined ? undefined : JSON.stringify(call.body)),
        ...(signal ? { signal } : {}),
      });
    let response = await attempt(false);
    if (response.status === 401) response = await attempt(true);
    // Told to come back — a read waiting for the graph, or a graph busy with queries over everything — it does,
    // a few times, as long as it is told.
    const toldToWait = (r: Response) => r.status === 429 || (r.status === 503 && "X-DocChain-After" in extra);
    for (let tries = 0; tries < CATCH_UP_TRIES && toldToWait(response); tries++) {
      await new Promise((done) => setTimeout(done, retryAfter(response) * 1000));
      response = await attempt(false);
    }
    if (!response.ok) throw errorFor(response.status, await detailOf(response), retryAfter(response));
    this.changes.saw(response.headers.get("X-DocChain-Seq"));
    return response;
  }
}

function retryAfter(response: Response): number {
  const seconds = Number(response.headers.get("Retry-After") ?? "1");
  return Number.isFinite(seconds) ? Math.min(Math.max(seconds, 0.05), 5) : 1;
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
