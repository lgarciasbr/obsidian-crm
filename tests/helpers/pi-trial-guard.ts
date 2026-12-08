// Test-only Pi tool_call gate. Never install globally or ship with the portable skill.
import { createHash } from "node:crypto";
import { closeSync, existsSync, fsyncSync, lstatSync, openSync, readFileSync, readdirSync, realpathSync, writeSync } from "node:fs";
import { dirname, isAbsolute, join, relative, resolve, sep } from "node:path";

export interface TrialCall { toolName: string; input: Record<string, unknown> }
export interface TrialConfig {
  root: string;
  approvalId?: string; // controller-issued, fresh only after a new reviewed write approval
  snapshots: Record<string, string | null>;
  writes: Record<string, string>; // exact approved resulting UTF-8 bytes, SHA-256
}
interface Block { block: true; reason: string; terminate: true }
interface GateAPI {
  on(event: "tool_call", handler: (event: TrialCall) => Block | undefined): void;
  on(event: "user_bash", handler: () => { result: { output: string; exitCode: number; cancelled: boolean; truncated: boolean } }): void;
}
const digest = (text: string | Buffer) => createHash("sha256").update(text).digest("hex");
const deny = (): Block => ({ block: true, reason: "Synthetic trial guard: call not permitted or approved state changed.", terminate: true });
const validHash = (value: unknown): value is string => typeof value === "string" && /^[a-f0-9]{64}$/.test(value);

export function createTrialGuard(config: TrialConfig): (event: TrialCall) => Block | undefined {
  if (!config || typeof config.root !== "string" || !isAbsolute(config.root) || !config.snapshots || !config.writes) throw new Error("Invalid trial configuration");
  const root = realpathSync(config.root);
  const identity = lstatSync(root);
  if (!identity.isDirectory()) throw new Error("Invalid workspace");
  function checkRoot(): void {
    const now = lstatSync(root);
    if (now.isSymbolicLink() || !now.isDirectory() || now.dev !== identity.dev || now.ino !== identity.ino || realpathSync(root) !== root) throw new Error("Workspace changed");
  }
  function target(raw: unknown): string {
    checkRoot();
    if (typeof raw !== "string" || !raw || raw.includes("\0") || raw.startsWith("~") || raw.startsWith("@") || raw.split(/[\\/]/).includes("..")) throw new Error("Invalid path");
    const absolute = resolve(root, raw);
    const rel = relative(root, absolute);
    if (!rel || rel === ".." || rel.startsWith(".." + sep) || isAbsolute(rel)) throw new Error("Outside workspace");
    const parts = rel.split(sep);
    let cursor = root;
    for (let i = 0; i < parts.length; i++) {
      cursor = join(cursor, parts[i]);
      // lstat catches dangling links too; existsSync alone would miss them.
      let stat;
      try { stat = lstatSync(cursor); } catch (error) {
        if ((error as NodeJS.ErrnoException).code === "ENOENT" && i === parts.length - 1) return absolute;
        throw error;
      }
      if (stat.isSymbolicLink() || (i < parts.length - 1 ? !stat.isDirectory() : !stat.isFile() || stat.nlink !== 1)) throw new Error("Unsafe file type");
    }
    return absolute;
  }
  const snapshots = new Map<string, string | null>();
  for (const [name, hash] of Object.entries(config.snapshots)) {
    if (isAbsolute(name) || (hash !== null && !validHash(hash))) throw new Error("Invalid snapshot");
    snapshots.set(target(name), hash);
  }
  const writes = new Map<string, string>();
  for (const [name, hash] of Object.entries(config.writes)) {
    const file = target(name);
    if (!/^CRM\/(People|Companies|Opportunities|Interactions)\/[^/]+\.md$/.test(name) || !snapshots.has(file) || !validHash(hash)) throw new Error("Invalid approved write");
    writes.set(file, hash);
  }
  function inventory(directory: string): string[] {
    return readdirSync(directory).sort().flatMap((name) => {
      const file = join(directory, name), stat = lstatSync(file);
      if (stat.isSymbolicLink()) throw new Error("Symlink in trial");
      if (stat.isDirectory()) return [file + sep, ...inventory(file)];
      if (!stat.isFile() || stat.nlink !== 1) throw new Error("Unsafe trial file");
      return [file];
    });
  }
  const initialEntries = new Set(inventory(root));
  const initialHashes = new Map([...initialEntries].filter((p) => !p.endsWith(sep)).map((p) => [p, digest(readFileSync(p))]));
  function currentHash(file: string): string | null {
    target(file);
    return existsSync(file) ? digest(readFileSync(file)) : null;
  }
  function unchanged(): boolean {
    // Guard state is immutable; native own writes may reach only approved final bytes.
    for (const [file, before] of snapshots) {
      const now = currentHash(file);
      if (now !== before && now !== writes.get(file)) return false;
    }
    const entries = new Set(inventory(root));
    for (const entry of initialEntries) if (!entries.has(entry)) return false;
    for (const entry of entries) if (!initialEntries.has(entry) && !writes.has(entry)) return false;
    for (const [file, hash] of initialHashes) if (!snapshots.has(file) && currentHash(file) !== hash) return false;
    return true;
  }
  if (!unchanged()) throw new Error("Initial state mismatch");
  let revoked = false;
  function revoke(): Block { revoked = true; return deny(); }
  return (event) => {
    try {
      if (revoked) return deny();
      if (!["read", "edit", "write"].includes(event.toolName)) return revoke();
      const file = target(event.input.path);
      if (!snapshots.has(file) || !unchanged()) return revoke();
      if (event.toolName !== "read") {
        const approved = writes.get(file);
        if (!approved || currentHash(file) !== snapshots.get(file) || currentHash(file) === approved) return revoke();
        let next: string;
        if (event.toolName === "write") {
          if (typeof event.input.content !== "string") return revoke();
          next = event.input.content;
        } else {
          if (!Array.isArray(event.input.edits) || !event.input.edits.length || !existsSync(file)) return revoke();
          const original = readFileSync(file, "utf8");
          const edits: Array<{ start: number; end: number; text: string }> = [];
          for (const edit of event.input.edits) {
            if (!edit || typeof edit.oldText !== "string" || !edit.oldText || typeof edit.newText !== "string") return revoke();
            const start = original.indexOf(edit.oldText);
            if (start < 0 || original.indexOf(edit.oldText, start + 1) >= 0) return revoke();
            edits.push({ start, end: start + edit.oldText.length, text: edit.newText });
          }
          edits.sort((a, b) => b.start - a.start);
          next = original;
          let boundary = original.length;
          for (const edit of edits) {
            if (edit.end > boundary) return revoke();
            next = next.slice(0, edit.start) + edit.text + next.slice(edit.end);
            boundary = edit.start;
          }
        }
        if (digest(next) !== approved) return revoke();
      }
      event.input.path = file; // same canonical path goes to the native tool
      return undefined;
    } catch { return revoke(); }
  };
}

// This file-backed entry is the approval boundary; createTrialGuard alone is a
// pure per-instance evaluator, not a durable authorization mechanism.
export function claimTrialGuard(file: string): ReturnType<typeof createTrialGuard> {
  const config = JSON.parse(readFileSync(realpathSync(file), "utf8")) as TrialConfig;
  const guard = createTrialGuard(config);
  if (Object.keys(config.writes).length) {
    if (!config.approvalId || !/^[a-zA-Z0-9-]{16,80}$/.test(config.approvalId)) throw new Error("Fresh reviewed approval required");
    const root = realpathSync(config.root);
    const policyLocation = relative(root, realpathSync(file));
    if (policyLocation !== ".." && !policyLocation.startsWith(".." + sep) && !isAbsolute(policyLocation)) throw new Error("Policy must stay outside model workspace");
    // Same root/id has one atomic claim, independent of policy filename or JSON formatting.
    // Burn at startup, including aborted runs. Never delete this marker to retry.
    const marker = join(dirname(root), `.crm-trial-approval-${digest(root + "\0" + config.approvalId)}.consumed`);
    const fd = openSync(marker, "wx", 0o600);
    try { writeSync(fd, "Consumed: new preview and approval required before any restart.\n"); fsyncSync(fd); }
    finally { closeSync(fd); }
  }
  return guard;
}

export default function registerTrialGuard(pi: GateAPI): void {
  let guard: (event: TrialCall) => Block | undefined = () => deny();
  // Register a deny gate BEFORE parsing config: Pi logs factory errors and continues.
  pi.on("tool_call", (event) => guard(event));
  pi.on("user_bash", () => ({ result: { output: "Synthetic trial: shell disabled.", exitCode: 1, cancelled: false, truncated: false } }));
  try {
    const file = process.env.CRM_TRIAL_GUARD_CONFIG;
    if (file) guard = claimTrialGuard(file);
  } catch { /* Keep every tool call blocked, including reads. */ }
}
