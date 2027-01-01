/** igni DocChain, from your own code: every call, as a person, an app or one of its spaces. */

export { DocChain, type ClientOptions, type Consistency } from "./client.js";
export { DocChainApi } from "./api.js";
export { Files, type NewFileOptions } from "./files.js";
export { Lines } from "./lines.js";
export * from "./errors.js";
export * from "./models.js";
export { idOf, slugOf, subjectOf, type Ref, type Slug, type Subject, type Thing } from "./refs.js";
export { InsideIgni, exchanged, supplied, type ExchangesTokens, type TokenSource } from "./tokens.js";
export { verifyWebhook, WebhookRejected, TOLERANCE, type WebhookBatch, type WebhookEvent } from "./webhooks.js";
