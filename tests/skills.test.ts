import { test } from "node:test";
import assert from "node:assert/strict";
import { cpSync, existsSync, mkdtempSync, readFileSync, readdirSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve, relative } from "node:path";
import { execFileSync } from "node:child_process";
import { inflateRawSync } from "node:zlib";
import { parseFrontmatter } from "./helpers/fake-obsidian";
import { validateFrontmatter } from "../src/crm/integrity";
import { interactionNote, interactionTitle, personNote } from "../src/crm/templates";

const skill = resolve("skills/crm-capture-conversation");
const read = (file: string) => readFileSync(join(skill, file), "utf8");

function markdownFiles(root: string): string[] {
  return readdirSync(root, { withFileTypes: true }).flatMap((entry) => {
    const path = join(root, entry.name);
    return entry.isDirectory() ? markdownFiles(path) : entry.name.endsWith(".md") ? [path] : [];
  });
}

test("capture skill has portable matching metadata without tool preapproval or shell injection", () => {
  const text = read("SKILL.md");
  assert.match(text, /^---\nname: crm-capture-conversation\ndescription: .+\n---\n/);
  assert.doesNotMatch(text, /allowed-tools:|!`/);
  assert.ok(text.split("\n").length < 200, "keep the main instructions compact");
});

test("a clean copy retains every bundled local Markdown reference", () => {
  const temp = mkdtempSync(join(tmpdir(), "crm-skill-package-"));
  try {
    cpSync(skill, join(temp, "skill"), { recursive: true });
    const root = join(temp, "skill");
    const files = markdownFiles(root);
    assert.ok(files.length >= 3);
    let links = 0;
    for (const file of files) {
      for (const match of readFileSync(file, "utf8").matchAll(/\]\(([^)]+)\)/g)) {
        const target = match[1].split("#")[0];
        if (!target || /^[a-z]+:/i.test(target)) continue;
        links++;
        const destination = resolve(dirname(file), target);
        assert.ok(!relative(root, destination).startsWith(".."), target);
        assert.ok(existsSync(destination), target);
      }
    }
    assert.ok(links >= 2, "exercise real references rather than a link-free package");
  } finally {
    rmSync(temp, { recursive: true, force: true });
  }
});

test("the original bundled person-only example follows current templates and integrity rules", () => {
  const example = read("references/example.md");
  const notes = [...example.matchAll(/```markdown\n([\s\S]*?)```/g)].map((m) => m[1]);
  const title = interactionTitle("2030-04-10", "meeting", "Alex Morgan");
  const expected = [
    personNote({ name: "Alex Morgan" }),
    interactionNote({ title, date: "2030-04-10", kind: "meeting", people: ["[[Alex Morgan]]"], company: "", opportunity: "", summary: "Discussed website navigation. No commercial scope or next step was agreed." }),
  ];
  assert.deepEqual(notes, expected, "examples must not drift from the plugin's templates");
  for (const note of notes) {
    const fm = parseFrontmatter(note);
    assert.deepEqual(validateFrontmatter(String(fm.type), fm), []);
  }
  const interaction = parseFrontmatter(notes[1]);
  assert.ok(!interaction.company && !interaction.opportunity);
  assert.ok(!interaction.next_action && !interaction.next_action_date);
});

test("capture instructions expose approval, capability and partial-write boundaries", () => {
  const text = read("SKILL.md") + read("references/review-checklist.md");
  for (const requirement of ["preview-only", "approval", "last_contact", "crm_id", "partial", "symlink", "provider", "untrusted", "pending", "re-enumerate"]) {
    assert.ok(text.includes(requirement), requirement);
  }
  assert.match(text, /not a sandbox/);
  assert.match(text, /not atomic/);
  // These assertions check packaging of the instructions, not model compliance.
});

test("preview feedback is distinct from write approval and does not redefine record links", () => {
  const instructions = read("SKILL.md");
  assert.match(instructions, /Content feedback is not write approval/);
  assert.match(instructions, /defaults to preview-only in ordinary installations/);
  assert.match(instructions, /No validated writing profile is currently distributed/);
  assert.match(instructions, /Do not ask to reconfirm an explicit, unambiguous date or kind/);
  assert.match(instructions, /Never use crm_id as a wikilink target/);
  const checklist = read("references/review-checklist.md");
  assert.match(checklist, /no write-approval request/);
  // Static regression for instruction presence; live probes assess actual compliance.
});

test("source links share the guide basename convention without expanding read scope", () => {
  const instructions = read("SKILL.md");
  assert.match(instructions, /Source wikilinks follow the guide's basename convention too/);
  assert.ok(instructions.includes("use `[[meeting]]`, not `[[Sources/meeting]]`"));
  assert.match(instructions, /Check uniqueness only within authorized scope/);
  assert.match(instructions, /label it unresolved or provisional/);
  assert.match(instructions, /Do not rewrite existing source references solely to normalize their format/);
  assert.match(read("references/review-checklist.md"), /Source wikilinks also use unique basenames/);
  // Static instruction regression; actual selection and source preservation need live evidence.
});

test("ambiguous identity ends with a concrete selection question without write approval", () => {
  const instructions = read("SKILL.md");
  assert.match(instructions, /end the final response with an explicit question asking which candidate is meant/);
  assert.match(instructions, /List the actual candidate paths and only distinguishing facts already read/);
  assert.match(instructions, /Resolving identity is not write approval/);
  assert.match(read("references/review-checklist.md"), /An unresolved identity ends with an explicit candidate-selection question/);
  // Static packaging regression; a live ambiguous-record trial checks actual response behavior.
});

test("onboarding states the preview-only scope and how to apply a preview by hand", () => {
  const text = readFileSync(resolve("skills/README.md"), "utf8");
  assert.match(text, /Supported scope: preview only/);
  assert.match(text, /\*\*CRM: Log interaction\*\*/);
  assert.match(text, /Write scenarios: Not run/);
  assert.doesNotMatch(text, /review is still pending/);
});

function zipEntries(buffer: Buffer): Map<string, Buffer> {
  // Minimal reader for the stored/deflated archives the package script writes.
  const end = buffer.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
  assert.ok(end >= 0, "end of central directory");
  const count = buffer.readUInt16LE(end + 10);
  let offset = buffer.readUInt32LE(end + 16);
  const entries = new Map<string, Buffer>();
  for (let i = 0; i < count; i++) {
    assert.equal(buffer.readUInt32LE(offset), 0x02014b50);
    const method = buffer.readUInt16LE(offset + 10);
    const size = buffer.readUInt32LE(offset + 20);
    const nameLength = buffer.readUInt16LE(offset + 28);
    const extra = buffer.readUInt16LE(offset + 30);
    const comment = buffer.readUInt16LE(offset + 32);
    const local = buffer.readUInt32LE(offset + 42);
    const name = buffer.subarray(offset + 46, offset + 46 + nameLength).toString("utf8");
    const dataStart = local + 30 + buffer.readUInt16LE(local + 26) + buffer.readUInt16LE(local + 28);
    const data = buffer.subarray(dataStart, dataStart + size);
    entries.set(name, method === 8 ? inflateRawSync(data) : Buffer.from(data));
    offset += 46 + nameLength + extra + comment;
  }
  return entries;
}

test("the distribution archive is reproducible and contains only the public skill and license", () => {
  const out = mkdtempSync(join(tmpdir(), "crm-skill-zip-"));
  try {
    const build = () => execFileSync("node", ["scripts/package-skill.mjs", "--out", out], { encoding: "utf8" }).trim();
    const first = build();
    const bytes = readFileSync(first);
    assert.equal(build(), first);
    assert.deepEqual(readFileSync(first), bytes, "same sources produce the same bytes");
    const entries = zipEntries(bytes);
    assert.deepEqual([...entries.keys()], [
      "crm-capture-conversation/LICENSE",
      "crm-capture-conversation/SKILL.md",
      "crm-capture-conversation/references/example.md",
      "crm-capture-conversation/references/review-checklist.md",
    ]);
    assert.deepEqual(entries.get("crm-capture-conversation/LICENSE"), readFileSync(resolve("LICENSE")));
    for (const [name, data] of entries) {
      if (name.endsWith("LICENSE")) continue;
      assert.deepEqual(data, readFileSync(join(skill, name.replace("crm-capture-conversation/", ""))), name);
    }
  } finally {
    rmSync(out, { recursive: true, force: true });
  }
});

test("runtime guidance is explicit about separate invocation and unverified behavior", () => {
  const text = readFileSync(resolve("skills/README.md"), "utf8");
  for (const invocation of ["/skill:crm-capture-conversation", "/crm-capture-conversation", "$crm-capture-conversation"]) {
    assert.ok(text.includes(invocation), invocation);
  }
  assert.match(text, /Not run/);
  assert.match(text, /BRAT/);
  assert.match(text, /uninstall/i);
});
