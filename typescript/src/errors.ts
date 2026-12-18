/** What the service said no with, by what the caller can do about it. */

/** The service refused a call; `status` and `detail` are its own. */
export class DocChainError extends Error {
  constructor(
    readonly status: number,
    readonly detail: string,
  ) {
    super(`${status}: ${detail}`);
    this.name = new.target.name;
  }
}

/** 401: the token was refused even after a fresh one. */
export class NotSignedIn extends DocChainError {}
/** 403 or 404: no such document, or not one the caller may open; the service does not say which. */
export class NotAllowed extends DocChainError {}
/** 409: somebody wrote first, or the thing is taken; read again and retry. */
export class Conflict extends DocChainError {}
/** 400 or 422: the call itself is wrong. */
export class Invalid extends DocChainError {}
/** 5xx: the service, or something it needs, cannot answer now. */
export class ServiceUnavailable extends DocChainError {}

/** The error a status stands for. */
export function errorFor(status: number, detail: string): DocChainError {
  if (status === 401) return new NotSignedIn(status, detail);
  if (status === 403 || status === 404) return new NotAllowed(status, detail);
  if (status === 409) return new Conflict(status, detail);
  if (status === 400 || status === 422) return new Invalid(status, detail);
  if (status >= 500) return new ServiceUnavailable(status, detail);
  return new DocChainError(status, detail);
}
