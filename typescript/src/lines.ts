/** An answer that streams: its columns, then each row as it comes, then how many there were. */

import { errorFor } from "./errors.js";

/**
 * A read's answer as it comes: iterate it for each row (an object of its columns), or `await all()` for every row.
 *
 *     for await (const row of docChain.sql.query({ sql: "SELECT title FROM bi.documents" })) console.log(row.title);
 *     const rows = await docChain.graph.cypherStream(query).all();
 *
 * Nothing is asked until it is read, and it can be read once. After the last row, `count` says how many rows the
 * read made and `truncated` whether `max_rows` cut them. A read that failed after rows had left throws once those
 * rows are given.
 */
export class Lines implements AsyncIterable<Record<string, unknown>> {
  /** The answer's columns, in order; known once the first line has come. */
  columns: string[] = [];
  /** How many rows the read made; known once the last line has come. */
  count: number | null = null;
  /** Whether `max_rows` cut the answer. */
  truncated = false;
  private read = false;

  constructor(private readonly opened: () => Promise<Response>) {}

  async *[Symbol.asyncIterator](): AsyncIterator<Record<string, unknown>> {
    if (this.read) throw new Error("an answer that streams is read once; ask again for another");
    this.read = true;
    const response = await this.opened();
    const reader = response.body?.getReader();
    if (!reader) return;
    const decoder = new TextDecoder();
    let pending = "";
    for (;;) {
      const { done, value } = await reader.read();
      pending += done ? decoder.decode() : decoder.decode(value, { stream: true });
      const lines = pending.split("\n");
      pending = done ? "" : (lines.pop() ?? "");
      for (const line of lines) {
        if (!line.trim()) continue;
        const parsed: unknown = JSON.parse(line);
        if (Array.isArray(parsed)) {
          yield Object.fromEntries(this.columns.map((column, at) => [column, parsed[at]]));
        } else if (parsed && typeof parsed === "object" && "columns" in parsed) {
          this.columns = [...(parsed as { columns: string[] }).columns];
        } else {
          const end = parsed as { rows?: number; truncated?: boolean; error?: string };
          this.count = end.rows ?? null;
          this.truncated = Boolean(end.truncated);
          if (end.error) throw errorFor(400, String(end.error));
        }
      }
      if (done) return;
    }
  }

  /** Every row, collected. */
  async all(): Promise<Record<string, unknown>[]> {
    const rows: Record<string, unknown>[] = [];
    for await (const row of this) rows.push(row);
    return rows;
  }
}
