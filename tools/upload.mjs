#!/usr/bin/env node
// Upload the BelRAI sandbox to a FHIR server: conformance resources, examples and the proposed API samples.
// Needs Node 18+ and a SUSHI build (fsh-generated/resources). No npm install needed.
//
//   node tools/upload.mjs                       everything, to http://localhost:8080/fhir
//   node tools/upload.mjs --only conformance    CodeSystems, ValueSets, StructureDefinitions, ConceptMaps
//   node tools/upload.mjs --only examples       the SUSHI example instances
//   node tools/upload.mjs --only api            the resources inside api-proposed/*.json
//   node tools/upload.mjs --server https://my.server/fhir --wait 300
//   FHIR_BASE=https://my.server/fhir node tools/upload.mjs
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const opt = (name, dflt) => { const i = args.indexOf(`--${name}`); return i >= 0 ? args[i + 1] : dflt; };
const base = (opt("server", process.env.FHIR_BASE) || "http://localhost:8080/fhir").replace(/\/$/, "");
const only = opt("only", "all");
const waitSeconds = Number(opt("wait", "0"));

const CONFORMANCE = ["CodeSystem", "ValueSet", "StructureDefinition", "ConceptMap", "SearchParameter", "NamingSystem", "CapabilityStatement"];

function readJsonDir(dir) {
  if (!existsSync(dir)) return [];
  return readdirSync(dir).filter(f => f.endsWith(".json")).map(f => JSON.parse(readFileSync(join(dir, f), "utf8")));
}

function collect() {
  const generated = readJsonDir(join(root, "fsh-generated", "resources")).filter(r => r.resourceType !== "ImplementationGuide");
  if (!generated.length && only !== "api") {
    console.error("No fsh-generated/resources: run 'sushi .' first.");
    process.exit(1);
  }
  const conformance = generated.filter(r => CONFORMANCE.includes(r.resourceType));
  const examples = generated.filter(r => !CONFORMANCE.includes(r.resourceType));
  // api-proposed holds responses (Bundles) and single resources: upload the resources they contain.
  const api = readJsonDir(join(root, "api-proposed")).flatMap(r =>
    r.resourceType === "Bundle" ? (r.entry || []).map(e => e.resource).filter(Boolean) : [r]);
  const unique = new Map(api.filter(r => r.id).map(r => [`${r.resourceType}/${r.id}`, r]));
  const order = r => CONFORMANCE.indexOf(r.resourceType);
  conformance.sort((a, b) => order(a) - order(b));
  return {
    conformance: ["all", "conformance"].includes(only) ? conformance : [],
    examples: ["all", "examples"].includes(only) ? examples : [],
    api: ["all", "api"].includes(only) ? [...unique.values()] : [],
  };
}

async function waitForServer() {
  const until = Date.now() + waitSeconds * 1000;
  for (;;) {
    try {
      const r = await fetch(`${base}/metadata`, { headers: { Accept: "application/fhir+json" } });
      if (r.ok) return;
    } catch { /* not up yet */ }
    if (Date.now() > until) { console.error(`Server not reachable: ${base}/metadata`); process.exit(1); }
    process.stdout.write(".");
    await new Promise(res => setTimeout(res, 5000));
  }
}

async function transaction(label, resources) {
  if (!resources.length) return true;
  const bundle = {
    resourceType: "Bundle",
    type: "transaction",
    entry: resources.map(r => ({ resource: r, request: { method: "PUT", url: `${r.resourceType}/${r.id}` } })),
  };
  const res = await fetch(base, {
    method: "POST",
    headers: { "Content-Type": "application/fhir+json", Accept: "application/fhir+json" },
    body: JSON.stringify(bundle),
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) {
    console.error(`\n${label}: HTTP ${res.status}`);
    for (const i of body.issue || []) console.error(`  ${i.severity}: ${i.diagnostics}`);
    return false;
  }
  console.log(`\n${label}: ${resources.length} resources`);
  (body.entry || []).forEach((e, n) => console.log(`  ${e.response?.status?.padEnd(12)} ${resources[n].resourceType}/${resources[n].id}`));
  return true;
}

if (waitSeconds) await waitForServer();
const sets = collect();
let ok = true;
// One transaction per kind: conformance first, so the server knows the code systems before the examples use them.
ok = (await transaction("Conformance", sets.conformance)) && ok;
ok = (await transaction("SUSHI examples", sets.examples)) && ok;
ok = (await transaction("Proposed API samples", sets.api)) && ok;
// A new search parameter only applies to resources stored after it: ask the server to reindex (HAPI: $reindex).
if (sets.conformance.some(r => r.resourceType === "SearchParameter")) {
  const r = await fetch(`${base}/$reindex`, {
    method: "POST",
    headers: { "Content-Type": "application/fhir+json", Accept: "application/fhir+json" },
    body: JSON.stringify({ resourceType: "Parameters", parameter: [{ name: "url", valueString: "Observation?" }] }),
  }).catch(() => null);
  console.log(r?.ok ? "\nReindex of Observation started (takes a few seconds)." : "\nReindex not available: new search parameters apply to new data only.");
}
console.log(ok ? `\nDone: ${base}` : "\nFinished with errors.");
process.exit(ok ? 0 : 1);
