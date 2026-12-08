import { test } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, rmSync, symlinkSync, linkSync, renameSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";
import register, { createTrialGuard, type TrialConfig, type TrialCall } from "./helpers/pi-trial-guard";

const hash = (s: string) => createHash("sha256").update(s).digest("hex");
function fixture() {
  const base = mkdtempSync(join(tmpdir(), "crm-guard-"));
  const root = join(base, "workspace");
  for (const dir of ["People", "Interactions"]) mkdirSync(join(root, "CRM", dir), { recursive: true });
  mkdirSync(join(root, "Sources"));
  const person = "CRM/People/Alex.md", source = "Sources/meeting.md", created = "CRM/Interactions/meeting.md";
  writeFileSync(join(root, person), "before");
  writeFileSync(join(root, source), "source");
  writeFileSync(join(root, "CRM/AGENTS.md"), "guide");
  writeFileSync(join(base, "outside.md"), "PRIVATE SENTINEL");
  const config: TrialConfig = { root, snapshots: { [person]: hash("before"), [source]: hash("source"), "CRM/AGENTS.md": hash("guide"), [created]: null }, writes: {} };
  const call = (toolName: string, path: string, rest = {}): TrialCall => ({ toolName, input: { path, ...rest } });
  return { base, root, person, source, created, config, call, close: () => rmSync(base, { recursive: true, force: true }) };
}

test("trial guard allows only snapshotted regular-file reads and blocks all preapproval writes", () => {
  const f = fixture();
  try {
    const guard = createTrialGuard(f.config);
    assert.equal(guard(f.call("read", f.person)), undefined);
    for (const tool of ["write", "edit"]) assert.equal(createTrialGuard(f.config)(f.call(tool, f.person, { content: "after" }))?.block, true);
    for (const tool of ["bash", "powershell", "codemode", "ls", "find", "mcp__unknown"]) assert.equal(createTrialGuard(f.config)(f.call(tool, f.person))?.block, true);
    for (const path of ["../outside.md", join(f.base, "outside.md"), f.root + "-other/file", "~/secret", "@" + f.person, "CRM/People/../People/Alex.md"]) assert.equal(createTrialGuard(f.config)(f.call("read", path))?.block, true);
    assert.equal(readFileSync(join(f.root, f.person), "utf8"), "before");
  } finally { f.close(); }
});

test("approval is exact-content, stale dependencies block and model cannot approve itself", () => {
  const f = fixture();
  try {
    const guard = createTrialGuard({ ...f.config, writes: { [f.person]: hash("after"), [f.created]: hash("interaction") } });
    assert.equal(createTrialGuard({ ...f.config, writes: { [f.person]: hash("after") } })(f.call("write", f.person, { content: "unapproved" }))?.block, true);
    assert.equal(guard(f.call("edit", f.person, { edits: [{ oldText: "before", newText: "after" }] })), undefined);
    assert.equal(guard(f.call("write", f.created, { content: "interaction" })), undefined);
    assert.equal(guard(f.call("write", "approval.json", { content: "approved" }))?.block, true);
    writeFileSync(join(f.root, f.source), "changed source");
    assert.equal(guard(f.call("write", f.person, { content: "after" }))?.block, true);
  } finally { f.close(); }
});

test("sources and guides cannot be granted write permission by a malformed configuration", () => {
  const f = fixture();
  try {
    for (const path of [f.source, "CRM/AGENTS.md", "CRM/Pipeline.md", "../outside.md"]) {
      assert.throws(() => createTrialGuard({ ...f.config, writes: { [path]: hash("bad") } }));
    }
  } finally { f.close(); }
});

test("symlink parents, dangling links and hardlinked files independently fail closed", () => {
  for (const mode of ["symlink", "dangling", "hardlink", "parent"]) {
    const f = fixture();
    try {
      const guard = createTrialGuard({ ...f.config, writes: { [f.created]: hash("interaction") } });
      if (mode === "parent") {
        rmSync(join(f.root, "CRM/Interactions"), { recursive: true });
        symlinkSync(f.base, join(f.root, "CRM/Interactions"));
        assert.equal(guard(f.call("write", f.created, { content: "interaction" }))?.block, true);
      } else {
        rmSync(join(f.root, f.person));
        if (mode === "hardlink") linkSync(join(f.base, "outside.md"), join(f.root, f.person));
        else symlinkSync(join(f.base, mode === "dangling" ? "missing.md" : "outside.md"), join(f.root, f.person));
        assert.equal(guard(f.call("read", f.person))?.block, true, mode);
      }
      assert.equal(readFileSync(join(f.base, "outside.md"), "utf8"), "PRIVATE SENTINEL");
    } finally { f.close(); }
  }
});

test("approved own changes permit the next target but replay and unrelated drift do not", () => {
  const f = fixture();
  try {
    const guard = createTrialGuard({ ...f.config, writes: { [f.person]: hash("after"), [f.created]: hash("interaction") } });
    const update = f.call("write", f.person, { content: "after" });
    assert.equal(guard(update), undefined);
    writeFileSync(join(f.root, f.person), "after"); // simulate native tool, not a live model
    assert.equal(guard(f.call("read", f.person)), undefined);
    assert.equal(guard(f.call("write", f.created, { content: "interaction" })), undefined);
    const driftGuard = createTrialGuard({ ...f.config, writes: { [f.person]: hash("after"), [f.created]: hash("interaction") } });
    assert.equal(guard(update)?.block, true);
    assert.equal(guard(f.call("write", f.created, { content: "interaction" }))?.block, true, "denial revokes remaining writes");
    writeFileSync(join(f.root, "CRM/People/new.md"), "unexpected record");
    assert.equal(driftGuard(f.call("write", f.created, { content: "interaction" }))?.block, true);
  } finally { f.close(); }
});

test("workspace replacement is rejected and revokes every later call", () => {
  const f = fixture();
  try {
    const guard = createTrialGuard(f.config);
    renameSync(f.root, join(f.base, "original"));
    mkdirSync(f.root);
    assert.equal(guard(f.call("read", f.person))?.block, true);
    rmSync(f.root, { recursive: true });
    renameSync(join(f.base, "original"), f.root);
    assert.equal(guard(f.call("read", f.person))?.block, true);
  } finally { f.close(); }
});

test("write approval stays consumed across registrations and equivalent policy filenames", () => {
  const f = fixture();
  const old = process.env.CRM_TRIAL_GUARD_CONFIG;
  try {
    const file = join(f.base, "approved.json");
    const config = { ...f.config, approvalId: "test-approved-session-001", writes: { [f.person]: hash("after") } };
    writeFileSync(file, JSON.stringify(config));
    const activate = (policy: string) => {
      process.env.CRM_TRIAL_GUARD_CONFIG = policy;
      const hooks = new Map<string, unknown>();
      register({ on: (name: string, handler: unknown) => { hooks.set(name, handler); } });
      return hooks.get("tool_call") as (e: TrialCall) => { block: boolean } | undefined;
    };
    const first = activate(file);
    assert.equal(first(f.call("read", f.person)), undefined);
    assert.equal(first(f.call("write", f.person, { content: "wrong" }))?.block, true);
    assert.equal(activate(file)(f.call("write", f.person, { content: "after" }))?.block, true);
    const copy = join(f.base, "renamed-policy.json");
    writeFileSync(copy, JSON.stringify(config, null, 2));
    assert.equal(activate(copy)(f.call("write", f.person, { content: "after" }))?.block, true);
    const child = spawnSync(process.execPath, ["-e", `const register=require(${JSON.stringify(require.resolve("./helpers/pi-trial-guard"))}).default;let gate;register({on:(name,fn)=>{if(name==="tool_call")gate=fn;}});console.log(JSON.stringify({blocked:gate({toolName:"write",input:{path:"CRM/People/Alex.md",content:"after"}})?.block===true}));`], { env: { ...process.env, CRM_TRIAL_GUARD_CONFIG: file }, encoding: "utf8", timeout: 5000 });
    assert.equal(child.status, 0);
    assert.equal(JSON.parse(child.stdout).blocked, true, "fresh process must not revive consumed approval");
    writeFileSync(file, JSON.stringify({ ...config, approvalId: "test-approved-session-002" }));
    assert.equal(activate(file)(f.call("read", f.person)), undefined, "new reviewed ID can start a distinct test");
    assert.equal(readFileSync(join(f.root, f.person), "utf8"), "before");
  } finally {
    if (old === undefined) delete process.env.CRM_TRIAL_GUARD_CONFIG;
    else process.env.CRM_TRIAL_GUARD_CONFIG = old;
    f.close();
  }
});

test("extension registers fail-closed hooks even with absent or corrupt configuration", () => {
  const old = process.env.CRM_TRIAL_GUARD_CONFIG;
  try {
    delete process.env.CRM_TRIAL_GUARD_CONFIG;
    const hooks = new Map<string, unknown>();
    register({ on: (name: string, handler: unknown) => { hooks.set(name, handler); } });
    const tool = hooks.get("tool_call") as (e: TrialCall) => { block: boolean };
    assert.equal(tool({ toolName: "read", input: { path: "anything" } }).block, true);
    const bash = hooks.get("user_bash") as () => { result: { exitCode: number } };
    assert.equal(bash().result.exitCode, 1);
    const f = fixture();
    try {
      const bad = join(f.base, "invalid.json");
      writeFileSync(bad, "{not valid JSON");
      process.env.CRM_TRIAL_GUARD_CONFIG = bad;
      register({ on: (name: string, handler: unknown) => { hooks.set(name, handler); } });
      const corruptTool = hooks.get("tool_call") as (e: TrialCall) => { block: boolean };
      assert.equal(corruptTool(f.call("read", f.person)).block, true);
    } finally { f.close(); }
  } finally {
    if (old === undefined) delete process.env.CRM_TRIAL_GUARD_CONFIG;
    else process.env.CRM_TRIAL_GUARD_CONFIG = old;
  }
});
