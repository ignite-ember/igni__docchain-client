/**
 * A document's files: added, read and removed, kept in the organisation's own S3-compatible store.
 *
 *     const report = await docChain.files.add(document, blob, { name: "report.pdf" });
 *     await docChain.chain.append(document, { content, base_n: 3, files: [report.id] });
 *     const bytes = await (await docChain.files.read(document, report)).arrayBuffer();
 *
 * A file is the document's from the version that names it; one no version names is removed after a day. A version's
 * `files` is every file it carries; left out, it carries those of the version before.
 */
import { FilesApi } from "./api.js";
import type { FileRow } from "./models.js";
import { idOf, slugOf, type Ref, type Slug } from "./refs.js";

/** What is said of a file as it is added. */
export interface NewFileOptions {
  /** A `File`'s own unless given; anything else needs one. */
  name?: string;
  /** A `Blob`'s own unless given. */
  contentType?: string;
  /** The person it is about, by user id or email (a CV, an ID scan): erasing them removes it. */
  about?: string;
}

type Content = Blob | Uint8Array<ArrayBuffer>;

/** `files`: a document's files, and the organisation's own store they are kept in. */
export class Files extends FilesApi {
  constructor(
    call: ConstructorParameters<typeof FilesApi>[0],
    private readonly put: (path: string, content: Content) => Promise<FileRow>,
    private readonly fetched: (url: string) => Promise<Response>,
  ) {
    super(call);
  }

  /** `content` kept for the document, to name in a version's `files`. */
  async add(slug: Slug, content: Content, options: NewFileOptions = {}): Promise<FileRow> {
    const blob = content instanceof Blob;
    const name = options.name || (blob && "name" in content ? String(content.name) : "");
    if (!name) throw new Error("a file needs a name");
    const announced = await this.announce(slug, {
      name,
      content_type: options.contentType || (blob && content.type) || "application/octet-stream",
      size: blob ? content.size : content.byteLength,
      about: options.about ?? "",
    });
    return this.send(slug, announced, content);
  }

  /** The bytes of a file already announced (`announce`); `add` does both. */
  send(slug: Slug, fileId: Ref, content: Content): Promise<FileRow> {
    const document = encodeURIComponent(slugOf(slug));
    return this.put(`/v1/docchain/shared/${document}/files/${encodeURIComponent(idOf(fileId))}/content`, content);
  }

  /** The file, as the answer to read it from: `.body` as it comes, or whole with `.blob()` or `.arrayBuffer()`. */
  async read(slug: Slug, fileId: Ref): Promise<Response> {
    const link = await this.link(slug, fileId);
    return this.fetched(link.url);
  }
}
