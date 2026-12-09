// Builds a reproducible ZIP of the public skill folder plus the license.
// Usage: node scripts/package-skill.mjs [--out <dir>]  (default: dist-skills/)
// Prints the archive path. Same sources always produce the same bytes.
import { mkdirSync, readdirSync, readFileSync, writeFileSync, lstatSync } from "node:fs";
import { join, relative, resolve, sep } from "node:path";
import { crc32, deflateRawSync } from "node:zlib";

const NAME = "crm-capture-conversation";
const root = resolve(import.meta.dirname, "..");
const source = join(root, "skills", NAME);
const version = JSON.parse(readFileSync(join(root, "manifest.json"), "utf8")).version;
const outIndex = process.argv.indexOf("--out");
const outDir = outIndex > 0 ? resolve(process.argv[outIndex + 1]) : join(root, "dist-skills");

function files(dir) {
  return readdirSync(dir).sort().flatMap((name) => {
    const path = join(dir, name);
    const stat = lstatSync(path);
    if (name.startsWith(".")) throw new Error(`Refusing hidden file: ${path}`);
    if (stat.isSymbolicLink()) throw new Error(`Refusing symlink: ${path}`);
    return stat.isDirectory() ? files(path) : [path];
  });
}

const entries = [
  { name: `${NAME}/LICENSE`, data: readFileSync(join(root, "LICENSE")) },
  ...files(source).map((path) => ({ name: `${NAME}/${relative(source, path).split(sep).join("/")}`, data: readFileSync(path) })),
].sort((a, b) => (a.name < b.name ? -1 : a.name > b.name ? 1 : 0));

const DOS_TIME = 0;
const DOS_DATE = (0 << 9) | (1 << 5) | 1; // 1980-01-01: fixed so builds are reproducible
const locals = [];
const centrals = [];
let offset = 0;
for (const { name, data } of entries) {
  const fileName = Buffer.from(name, "utf8");
  const compressed = deflateRawSync(data, { level: 9 });
  const crc = crc32(data);
  const header = Buffer.alloc(30);
  header.writeUInt32LE(0x04034b50, 0);
  header.writeUInt16LE(20, 4);
  header.writeUInt16LE(0x0800, 6); // UTF-8 names
  header.writeUInt16LE(8, 8);
  header.writeUInt16LE(DOS_TIME, 10);
  header.writeUInt16LE(DOS_DATE, 12);
  header.writeUInt32LE(crc, 14);
  header.writeUInt32LE(compressed.length, 18);
  header.writeUInt32LE(data.length, 22);
  header.writeUInt16LE(fileName.length, 26);
  locals.push(header, fileName, compressed);
  const central = Buffer.alloc(46);
  central.writeUInt32LE(0x02014b50, 0);
  central.writeUInt16LE(0x0314, 4); // made by Unix, spec 2.0
  central.writeUInt16LE(20, 6);
  central.writeUInt16LE(0x0800, 8);
  central.writeUInt16LE(8, 10);
  central.writeUInt16LE(DOS_TIME, 12);
  central.writeUInt16LE(DOS_DATE, 14);
  central.writeUInt32LE(crc, 16);
  central.writeUInt32LE(compressed.length, 20);
  central.writeUInt32LE(data.length, 24);
  central.writeUInt16LE(fileName.length, 28);
  central.writeUInt32LE((0o100644 << 16) >>> 0, 38);
  central.writeUInt32LE(offset, 42);
  centrals.push(central, fileName);
  offset += header.length + fileName.length + compressed.length;
}
const centralSize = centrals.reduce((sum, part) => sum + part.length, 0);
const end = Buffer.alloc(22);
end.writeUInt32LE(0x06054b50, 0);
end.writeUInt16LE(entries.length, 8);
end.writeUInt16LE(entries.length, 10);
end.writeUInt32LE(centralSize, 12);
end.writeUInt32LE(offset, 16);

mkdirSync(outDir, { recursive: true });
const archive = join(outDir, `${NAME}-${version}.zip`);
writeFileSync(archive, Buffer.concat([...locals, ...centrals, end]));
process.stdout.write(`${archive}\n`);
