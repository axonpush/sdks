/**
 * Cross-language parity over the hand-written resource layer.
 *
 * ts-sdk already had a parity test, but it lived inside the TypeScript package
 * and hard-coded the method list, so it compared TypeScript against a copy of
 * itself and could not tell when Python fell behind. This reads the actual
 * source of each package and compares them to each other.
 *
 * Naming convention differs by language, so names are normalised before
 * comparison: listAll / list_all / ListAll all reduce to `listall`.
 *
 *   bun run tools/surface-diff.ts
 */
import { readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");

const normalise = (name: string): string => name.replace(/[_-]/g, "").toLowerCase();

/** Resources are one file per resource in both packages, `_`-prefixed files excluded. */
function readDir(dir: string, ext: string): string[] {
  try {
    return readdirSync(join(root, dir))
      .filter((f) => f.endsWith(ext) && !f.startsWith("_") && f !== `index${ext}`)
      .sort();
  } catch {
    return [];
  }
}

function typescriptSurface(): Map<string, Set<string>> {
  const out = new Map<string, Set<string>>();
  for (const file of readDir("packages/typescript/src/resources", ".ts")) {
    if (file.endsWith(".test.ts")) continue;
    const text = readFileSync(join(root, "packages/typescript/src/resources", file), "utf-8");
    const methods = new Set<string>();
    // `async name(` / `name(` at class-member indentation, skipping the ctor
    for (const m of text.matchAll(/^ {2}(?:async\s+)?([a-zA-Z][a-zA-Z0-9_]*)\s*\(/gm)) {
      if (m[1] !== "constructor") methods.add(normalise(m[1]));
    }
    out.set(normalise(file.replace(/\.ts$/, "")), methods);
  }
  return out;
}

function pythonSurface(): Map<string, Set<string>> {
  const out = new Map<string, Set<string>>();
  for (const file of readDir("packages/python/src/axonpush/resources", ".py")) {
    const text = readFileSync(join(root, "packages/python/src/axonpush/resources", file), "utf-8");
    const methods = new Set<string>();
    for (const m of text.matchAll(/^ {4}(?:async\s+)?def\s+([a-zA-Z][a-zA-Z0-9_]*)\s*\(/gm)) {
      if (!m[1].startsWith("_")) methods.add(normalise(m[1]));
    }
    out.set(normalise(file.replace(/\.py$/, "")), methods);
  }
  return out;
}

function dotnetOperationsSurface(): Map<string, Set<string>> {
  const out = new Map<string, Set<string>>();
  for (const file of readDir("packages/dotnet/src/AxonPush/Operations", ".g.cs")) {
    if (!file.endsWith("Resource.g.cs")) continue;
    const source = readFileSync(
      join(root, "packages/dotnet/src/AxonPush/Operations", file),
      "utf-8",
    );
    const methods = new Set<string>();
    for (const match of source.matchAll(/public Task<[^\n]+> (\w+)Async\(/g))
      methods.add(normalise(match[1]));
    out.set(normalise(file.replace(/Resource\.g\.cs$/, "")), methods);
  }
  return out;
}

/** TypeScript methods marked `@deprecated` are aliases newer SDKs need not copy. */
function typescriptDeprecated(): Set<string> {
  const out = new Set<string>();
  for (const file of readDir("packages/typescript/src/resources", ".ts")) {
    const text = readFileSync(join(root, "packages/typescript/src/resources", file), "utf-8");
    for (const m of text.matchAll(/@deprecated[^\n]*\*\/\s*\n\s*(?:async\s+)?([a-zA-Z]\w*)\s*\(/g))
      out.add(`${normalise(file.replace(/\.ts$/, ""))}.${normalise(m[1])}`);
  }
  return out;
}

/** Go services are `XService` types with methods across generated and hand-written files. */
function goSurface(): Map<string, Set<string>> {
  const out = new Map<string, Set<string>>();
  const files = readDir("packages/go", ".go").filter((f) => !f.endsWith("_test.go"));
  for (const file of files) {
    const text = readFileSync(join(root, "packages/go", file), "utf-8");
    for (const m of text.matchAll(/^func \(\w+ \*(\w+)Service\) ([A-Z]\w*)\(/gm)) {
      const resource = normalise(m[1]);
      if (!out.has(resource)) out.set(resource, new Set());
      out.get(resource)?.add(normalise(m[2]));
    }
  }
  return out;
}

const ts = typescriptSurface();
const py = pythonSurface();

if (ts.size === 0 || py.size === 0) {
  console.log(`could not read a surface (ts=${ts.size} resources, py=${py.size} resources)`);
  process.exit(1);
}

let failed = false;
const resources = [...new Set([...ts.keys(), ...py.keys()])].sort();

console.log(`comparing ${resources.length} resources\n`);
for (const resource of resources) {
  const a = ts.get(resource);
  const b = py.get(resource);
  if (!a) {
    console.log(`  FAIL  ${resource}: missing from typescript`);
    failed = true;
    continue;
  }
  if (!b) {
    console.log(`  FAIL  ${resource}: missing from python`);
    failed = true;
    continue;
  }
  const onlyTs = [...a].filter((m) => !b.has(m)).sort();
  const onlyPy = [...b].filter((m) => !a.has(m)).sort();
  if (onlyTs.length === 0 && onlyPy.length === 0) {
    console.log(`  ok    ${resource} (${a.size} methods)`);
    continue;
  }
  failed = true;
  console.log(`  FAIL  ${resource}`);
  if (onlyTs.length > 0) console.log(`          typescript only: ${onlyTs.join(", ")}`);
  if (onlyPy.length > 0) console.log(`          python only:     ${onlyPy.join(", ")}`);
}

const dotnet = dotnetOperationsSurface();
for (const resource of [
  "audit",
  "auditproduct",
  "activity",
  "observations",
  "templates",
  "workspaces",
  "telemetry",
  "capabilities",
  "workflows",
]) {
  const expected = ts.get(resource);
  const actual = dotnet.get(resource);
  if (
    !expected ||
    !actual ||
    expected.size !== actual.size ||
    [...expected].some((method) => !actual.has(method))
  ) {
    console.log(`  FAIL  dotnet ${resource}: resource methods differ`);
    failed = true;
  } else console.log(`  ok    dotnet ${resource} (${actual.size} methods)`);
}

const go = goSurface();
const deprecated = typescriptDeprecated();
for (const [resource, methods] of [...ts.entries()].sort()) {
  if (methods.size === 0) continue;
  const actual = go.get(resource);
  const missing = [...methods].filter(
    (m) => !actual?.has(m) && !deprecated.has(`${resource}.${m}`),
  );
  if (missing.length > 0) {
    console.log(`  FAIL  go ${resource}: missing ${missing.sort().join(", ")}`);
    failed = true;
  } else console.log(`  ok    go ${resource} (${actual?.size ?? 0} methods)`);
}
const goOnly = [...go.keys()].filter((r) => !ts.has(r)).sort();
if (goOnly.length > 0)
  console.log(`  info  go also exposes generated services: ${goOnly.join(", ")}`);

if (failed) {
  console.log("\nthe SDKs have drifted apart");
  process.exit(1);
}
console.log("\nsurfaces match");
