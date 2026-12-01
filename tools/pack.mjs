#!/usr/bin/env node
// Build a FHIR NPM package (.tgz) from the SUSHI output, for the FHIR validator, a HAPI server or another IG.
//   sushi . && node tools/pack.mjs
// Output: output/<id>-<version>.tgz with
//   package/package.json, package/.index.json     package metadata and index
//   package/<Type>-<id>.json                      profiles, extensions, code systems, value sets, concept maps
//   package/example/<Type>-<id>.json              the SUSHI examples and the proposed API samples
//   package/other/api-examples/...                captured requests and responses (node tools/capture.mjs), if any
// Needs Node 18+ and tar (built into Windows 10+, macOS and Linux).
import { readFileSync, readdirSync, existsSync, mkdirSync, rmSync, writeFileSync, cpSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const config = readFileSync(join(root, "sushi-config.yaml"), "utf8");
const field = name => (config.match(new RegExp(`^${name}:\\s*"?([^"\\n]+)"?`, "m")) || [])[1]?.trim();
const id = field("id"), version = field("version"), canonical = field("canonical"), fhirVersion = field("fhirVersion");
const deps = {};
const depBlock = config.split(/^dependencies:\s*$/m)[1] || "";
for (const line of depBlock.split("\n")) {
  const m = line.match(/^\s{2}([\w.-]+):\s*([\w.-]+)\s*$/);
  if (m) deps[m[1]] = m[2]; else if (line.trim() && !line.startsWith(" ")) break;
}

const src = join(root, "fsh-generated", "resources");
if (!existsSync(src)) { console.error("No fsh-generated/resources: run 'sushi .' first."); process.exit(1); }

const work = join(root, "output", "pack");
rmSync(work, { recursive: true, force: true });
const pkg = join(work, "package");
mkdirSync(join(pkg, "example"), { recursive: true });

const CONFORMANCE = ["CodeSystem", "ValueSet", "StructureDefinition", "ConceptMap", "SearchParameter", "NamingSystem", "CapabilityStatement", "OperationDefinition"];
const index = [];
const put = (resource, folder) => {
  const name = `${resource.resourceType}-${resource.id}.json`;
  writeFileSync(join(folder, name), JSON.stringify(resource, null, 2));
  if (folder === pkg) index.push({ filename: name, resourceType: resource.resourceType, id: resource.id, url: resource.url, version: resource.version, kind: resource.kind, type: resource.type });
};

for (const f of readdirSync(src).filter(f => f.endsWith(".json"))) {
  const r = JSON.parse(readFileSync(join(src, f), "utf8"));
  if (r.resourceType === "ImplementationGuide") continue;
  put(r, CONFORMANCE.includes(r.resourceType) ? pkg : join(pkg, "example"));
}
const api = join(root, "api-proposed");
if (existsSync(api)) for (const f of readdirSync(api).filter(f => f.endsWith(".json"))) {
  const r = JSON.parse(readFileSync(join(api, f), "utf8"));
  r.id ??= f.replace(/\.json$/, "");
  put(r, join(pkg, "example"));
}
const captured = join(root, "api-examples");
if (existsSync(captured)) cpSync(captured, join(pkg, "other", "api-examples"), { recursive: true });

writeFileSync(join(pkg, "package.json"), JSON.stringify({
  name: id, version, canonical, fhirVersions: [fhirVersion], type: "IG",
  title: field("title"), description: field("description"), license: field("license"),
  dependencies: { "hl7.fhir.r4.core": "4.0.1", ...deps },
  date: new Date().toISOString().replace(/\D/g, "").slice(0, 14),
}, null, 2));
writeFileSync(join(pkg, ".index.json"), JSON.stringify({ "index-version": 1, files: index }, null, 2));

const out = join(root, "output", `${id}-${version}.tgz`);
// Relative paths only: GNU tar (Git Bash) reads "E:\..." as a remote host.
execFileSync("tar", ["-czf", `../${id}-${version}.tgz`, "package"], { cwd: work, stdio: "inherit" });
rmSync(work, { recursive: true, force: true });
console.log(`${out}\n  ${index.length} conformance resources, dependencies: ${Object.entries(deps).map(([k, v]) => `${k}#${v}`).join(", ")}`);
