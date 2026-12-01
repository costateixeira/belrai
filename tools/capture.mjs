#!/usr/bin/env node
// Capture request/response examples by running the Bruno collection against a server.
//   node tools/capture.mjs                     run bruno/ with environment "local", write api-examples/
//   node tools/capture.mjs --env local --folder "03 Evolution of a score"
//   node tools/capture.mjs --report run.json   convert an existing "bru run --output" report
// Output, per request:
//   api-examples/<folder>/<NN-name>.http            the request as sent (method, URL, headers, body)
//   api-examples/<folder>/<NN-name>.response.json   the response body (a FHIR resource)
// and api-examples/README.md, an index with the status of each request: paste it in an IG page or a ticket.
// Needs Node 18+; runs Bruno CLI with npx (@usebruno/cli) unless --report is given.
import { readFileSync, writeFileSync, mkdirSync, rmSync } from "node:fs";
import { join, dirname, basename } from "node:path";
import { fileURLToPath } from "node:url";
import { execSync } from "node:child_process";
import { tmpdir } from "node:os";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const opt = (name, dflt) => { const i = args.indexOf(`--${name}`); return i >= 0 ? args[i + 1] : dflt; };
const env = opt("env", "local");
const folder = opt("folder");
let report = opt("report");

if (!report) {
  report = join(tmpdir(), `belrai-bruno-${Date.now()}.json`);
  const target = folder ? `"${folder}"` : "";
  console.log(`Running Bruno (${folder || "whole collection"}, env ${env}) ...`);
  try {
    execSync(`npx -y @usebruno/cli@2 run ${target} --env ${env} --output "${report}"`, { cwd: join(root, "bruno"), stdio: "ignore" });
  } catch { /* failing tests still produce a report */ }
}

const data = JSON.parse(readFileSync(report, "utf8"));
const results = Array.isArray(data) ? data.flatMap(d => d.results) : data.results;
const out = join(root, "api-examples");
if (!folder) rmSync(out, { recursive: true, force: true });

const index = ["# BelRAI API examples", "", `Captured ${new Date().toISOString().slice(0, 10)} from the Bruno collection, environment \`${env}\`.`, ""];
let current = "";
for (const r of results) {
  const file = (r.test?.filename || r.path || r.name).replace(/\\/g, "/");
  const [dir, name] = [dirname(file), basename(file, ".bru")];
  mkdirSync(join(out, dir), { recursive: true });
  const req = r.request || {};
  const headers = Object.entries(req.headers || {}).map(([k, v]) => `${k}: ${v}`).join("\n");
  let body = req.data;
  if (body && typeof body !== "string") body = JSON.stringify(body, null, 2);
  if (body && req.headers?.["content-type"]?.includes("x-www-form-urlencoded")) body = decodeURIComponent(body).split("&").join("\n&");
  writeFileSync(join(out, dir, `${name}.http`), `${req.method} ${decodeURI(req.url || "")}\n${headers}\n${body ? `\n${body}\n` : ""}`);
  const res = r.response || {};
  writeFileSync(join(out, dir, `${name}.response.json`), JSON.stringify(res.data ?? null, null, 2) + "\n");
  if (dir !== current) { index.push("", `## ${dir}`, "", "| Request | Status | Tests |", "|---|---|---|"); current = dir; }
  const tests = r.testResults || [];
  const passed = tests.filter(t => t.status === "pass").length;
  const link = encodeURI(`${dir}/${name}`);
  const call = `${req.method} ${decodeURI(req.url || "").replace(/^https?:\/\/[^/]+\/fhir/, "")}`.slice(0, 160).replace(/\|/g, "\\|");
  index.push(`| [${r.name || name}](${link}.http): \`${call}\` | [${res.status}](${link}.response.json) | ${passed}/${tests.length} |`);
}
writeFileSync(join(out, "README.md"), index.join("\n") + "\n");
console.log(`${results.length} requests captured in ${out}`);
