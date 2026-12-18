/** Where the client's token comes from: igni-client's exchange, igni's loopback door, or the caller. */

import { NotSignedIn } from "./errors.js";

/** A token for DocChain; `fresh` asks for one other than a refused one. */
export interface TokenSource {
  token(fresh: boolean): Promise<string>;
}

/** igni-client's `Person`, `ApiKey`, `App` or `Space`: anything with `tokenFor(audience)`. */
export interface ExchangesTokens {
  tokenFor(audience: string): Promise<string>;
}

/** The identity's token for DocChain's URL; igni-client keeps and renews it. */
export function exchanged(identity: ExchangesTokens, audience: string): TokenSource {
  return { token: () => identity.tokenFor(audience) };
}

/** A token from `supply`, called before each call. */
export function supplied(supply: () => string | Promise<string>): TokenSource {
  return { token: async () => supply() };
}

interface Issued {
  access_token: string;
  expires_in?: number;
  service_url?: string;
}

/** The token igni hands an extension or a VM for DocChain, on its loopback door. */
export class InsideIgni implements TokenSource {
  static readonly REFRESH = "X-Igni-Token-Refresh";
  private held: Issued | null = null;
  private until = 0;

  constructor(
    private readonly url = process.env.IGNI_SERVICE_TOKEN_URL ?? "",
    private readonly secret = process.env.IGNI_SERVICE_TOKEN_SECRET ?? "",
    private readonly fetcher: typeof fetch = fetch,
  ) {}

  async token(fresh: boolean): Promise<string> {
    if (fresh || this.held === null || Date.now() >= this.until) await this.fetchToken(fresh);
    return this.held!.access_token;
  }

  /** DocChain's URL, as the door names it. */
  async serviceUrl(): Promise<string> {
    if (this.held === null) await this.fetchToken(false);
    return this.held!.service_url ?? "";
  }

  private async fetchToken(fresh: boolean): Promise<void> {
    if (!this.url || !this.secret) {
      throw new NotSignedIn(401, "not inside igni: IGNI_SERVICE_TOKEN_URL and IGNI_SERVICE_TOKEN_SECRET are not set");
    }
    const headers: Record<string, string> = { Authorization: `Bearer ${this.secret}` };
    if (fresh) headers[InsideIgni.REFRESH] = "1";
    const response = await this.fetcher(this.url, { headers });
    if (!response.ok) throw new NotSignedIn(response.status, `igni gave no token: ${(await response.text()).slice(0, 200)}`);
    this.held = (await response.json()) as Issued;
    this.until = Date.now() + Math.max((this.held.expires_in ?? 600) - 60, 0) * 1000;
  }
}
