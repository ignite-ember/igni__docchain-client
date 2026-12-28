/**
 * A request takes the thing where it takes its id: a group, a type, a project, a person, an app, a document.
 * What goes on the wire is the id, the slug or the subject, as if the string had been passed. Driven against a
 * stand-in `fetch`, so the wire is what is checked.
 */
import { describe, expect, it } from "vitest";

import { DocChain } from "./client.js";
import type { Colleague, DocumentType, Group, OrganisationApp, ProjectRow, WatchView } from "./models.js";
import { idOf, slugOf, subjectOf } from "./refs.js";

const URL_ = "https://docchain.test";
const COMMITTEE: Group = { id: "g-1", project_id: "p-1", name: "committee", label: "", members: [] };
const RISK = { id: "t-1", project_id: "p-1" } as unknown as DocumentType;
const REGISTER = { project_id: "p-1", name: "Register" } as unknown as ProjectRow;
const ANA: Colleague = { user_id: "u-ana", email: "ana@acme.test", name: "Ana" };
const BOT: OrganisationApp = { identity: "app:intake", app_id: "intake", name: "Intake bot" };
const DOC = { url: "https://docchain.test/d/s-1", slug: "s-1", version: 1 };
const WATCH = { id: "w-1", name: "High and open" } as unknown as WatchView;

function service() {
  const seen: { url: URL; method: string; body: unknown }[] = [];
  const fetcher = (async (input: RequestInfo | URL, init: RequestInit = {}) => {
    seen.push({
      url: new URL(String(input)),
      method: init.method ?? "GET",
      body: init.body ? JSON.parse(String(init.body)) : undefined,
    });
    return new Response(JSON.stringify({ id: "x", hits: [], people: [], types: [] }), { status: 200 });
  }) as typeof fetch;
  return { seen, docChain: DocChain.withToken(URL_, () => "t", { fetch: fetcher }) };
}

describe("a thing stands for its id", () => {
  it("in the BI export's configuration: the type and the field", async () => {
    const { seen, docChain } = service();
    const impact = { id: "f".repeat(32), name: "impact" };

    await docChain.bi.setConfig({
      config: {
        types: [
          {
            type_id: RISK,
            exclude_fields: ["notes"],
            column_names: [{ field_id: impact, column: "impact" }],
            relation_columns: [{ type: "mitigates", column: "mitigated_by", direction: "in" }],
          },
        ],
      },
      if_version: 1,
    });

    expect([seen[0].method, seen[0].url.pathname]).toEqual(["PUT", "/v1/docchain/bi/config"]);
    expect(seen[0].body).toEqual({
      config: {
        types: [
          {
            type_id: "t-1",
            exclude_fields: ["notes"],
            column_names: [{ field_id: "f".repeat(32), column: "impact" }],
            relation_columns: [{ type: "mitigates", column: "mitigated_by", direction: "in" }],
          },
        ],
      },
      if_version: 1,
    });
  });

  it("in a watch: its project, its type, and whom it tells", async () => {
    const { seen, docChain } = service();

    await docChain.watches.create({
      name: "High and open",
      project_id: REGISTER,
      type_id: RISK,
      condition: { state: ["open"] },
      notify: [COMMITTEE, ANA, BOT, "field:owner"],
      document_ids: [DOC, "d-2"],
    });

    expect(seen[0].body).toMatchObject({
      project_id: "p-1",
      type_id: "t-1",
      notify: ["group:g-1", "u-ana", "app:intake", "field:owner"],
      document_ids: ["s-1", "d-2"],
      condition: { state: ["open"] },
    });
  });

  it("however deep: a type's rules and transitions, a bulk request's documents", async () => {
    const { seen, docChain } = service();

    await docChain.createType(REGISTER, {
      name: "risk",
      access: [{ who: COMMITTEE, grants: "read" }],
      transitions: [{ from_state: "a", to_state: "b", by: [COMMITTEE] }],
    });
    await docChain.bulkAccess({ documents: [{ slug: DOC, readers: [COMMITTEE], writers: [ANA] }] });

    expect(seen[0].url.pathname).toBe("/v1/docchain/projects/p-1/types");
    expect(seen[0].body).toMatchObject({
      access: [{ who: "group:g-1", grants: "read" }],
      transitions: [{ by: ["group:g-1"] }],
    });
    expect(seen[1].body).toEqual({ documents: [{ slug: "s-1", readers: ["group:g-1"], writers: ["u-ana"] }] });
  });

  it("leaves free-form values alone, whatever their keys", async () => {
    const { seen, docChain } = service();

    await docChain.graph.cypher({ cypher: "RETURN $x", parameters: { owner_id: { id: "kept as it is" } } });

    // The client's default timeout comes along; the parameters go as given.
    expect(seen[0].body).toEqual({ cypher: "RETURN $x", parameters: { owner_id: { id: "kept as it is" } }, timeout: 10 });
  });

  it("in a path and a query", async () => {
    const { seen, docChain } = service();

    await docChain.addGroupMember(COMMITTEE, { member: ANA });
    await docChain.removeGroupMember(COMMITTEE, BOT);
    await docChain.watches.pause(WATCH);
    await docChain.chain.whoHasAccess(DOC);
    await docChain.graph.search({ q: "rollback", project_id: REGISTER });

    expect(seen.map((s) => s.url.pathname)).toEqual([
      "/v1/docchain/groups/g-1/members",
      "/v1/docchain/groups/g-1/members/app%3Aintake",
      "/v1/docchain/watches/w-1/pause",
      "/v1/docchain/shared/s-1/who-has-access",
      "/v1/docchain/shared/search",
    ]);
    expect(seen[0].body).toEqual({ member: "u-ana" });
    expect(seen[4].url.searchParams.get("project_id")).toBe("p-1");
  });

  it("sends a string as it is", async () => {
    const { seen, docChain } = service();

    await docChain.watches.create({ name: "x", project_id: "p-9", notify: ["group:g-9", "role:admin"] });

    expect(seen[0].body).toEqual({ name: "x", project_id: "p-9", notify: ["group:g-9", "role:admin"] });
  });

  it("says what is missing", () => {
    expect(() => idOf({}, "type_id")).toThrow("has no type_id or id");
    expect(() => slugOf(COMMITTEE)).toThrow("has no slug");
    expect(() => subjectOf({})).toThrow("names nobody");
    expect(idOf(ANA, "id")).toBe("u-ana");
  });
});
