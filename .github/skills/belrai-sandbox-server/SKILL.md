---
name: belrai-sandbox-server
description: Launch a local HAPI FHIR server with Docker, load the BelRAI profiles, terminology and examples into it, browse it in the web UI, and fix the usual problems. Use when someone wants a FHIR server to try the BelRAI specification, upload the spec or examples, reset the server, or point the tools at another server.
---

# BelRAI sandbox server

A HAPI FHIR R4 server (`hapiproject/hapi`, pinned in `docker/docker-compose.yml`) with HL7 Belgium be-core 2.2.0 preloaded. The BelRAI artifacts and data are uploaded by a script, so they can be reloaded without restarting.

## Prerequisites

- Docker Desktop (Windows, macOS) or Docker Engine with the compose plugin (Linux). Check: `docker compose version`.
- Node.js 18 or later, for the scripts in `tools/` (no `npm install` needed). Check: `node --version`.
- SUSHI, to build the FHIR resources from FSH: see the `belrai-examples` skill. `fsh-generated/` is not in git.

## Start, load, use

```bash
docker compose -f docker/docker-compose.yml up -d     # first start: image pull + be-core install, 1-3 minutes
sushi .                                                # FSH -> fsh-generated/resources
node tools/upload.mjs --wait 300                       # waits for the server, then uploads
```

- FHIR base: `http://localhost:8080/fhir`
- Web UI (HAPI tester): `http://localhost:8080/` - browse resources, run searches, see `_history`.
- Home page: `http://localhost:8080/web/apps/index.html`; validator: `http://localhost:8080/web/apps/validator/index.html` (drop a JSON resource, pick a profile, see the OperationOutcome).
- Branding and pages come from `docker/hapi-web/` (from https://github.com/hl7-be/sandbox): `custom/` has the logo, favicon and `welcome.html` of the HAPI web UI, `apps/` the static pages. To change the logo, replace `custom/logo.jpg` and restart (`docker compose -f docker/docker-compose.yml restart`). See `docker/hapi/belrai.yaml` for why each folder is mounted one level down.
- Upload in parts: `node tools/upload.mjs --only conformance|examples|api`.
- Other server: `node tools/upload.mjs --server https://host/fhir` or `FHIR_BASE=... node tools/upload.mjs`.

`upload.mjs` sends one transaction per group, with `PUT` so it can be rerun: conformance (code systems, value sets, profiles, concept map, search parameter), then the SUSHI examples, then the resources inside `api-proposed/*.json`. When a search parameter is uploaded it asks the server to `$reindex`.

Data after upload: patient SSIN `85010112345` with evaluations 292, 348, 401 (cADL 2, 1, 0; sBMI 28.5 on 292); patient `92030412345` with the SUSHI examples.

## Stop and reset

```bash
docker compose -f docker/docker-compose.yml stop        # keep data
docker compose -f docker/docker-compose.yml down -v      # delete everything (volume hapi-data)
docker compose -f docker/docker-compose.yml logs -f hapi # follow the log
```

## Server settings and why (`docker/hapi/belrai.yaml`)

| Setting | Why |
|---|---|
| `client_id_strategy: ANY` | the API uses numeric ids (`Observation/292`); HAPI refuses them by default (HAPI-0960) |
| `allow_external_references`, no referential integrity | subjects and practitioners are identifiers, not resources on this server |
| `reuse_cached_search_results_millis: 0` | otherwise a search repeated within 60 s does not see new data |
| Hibernate Search (Lucene) | needed for `$expand` of value sets with filters (`kind = "scale"`) and `code:in` |
| `expunge_enabled` | the Bruno clean-up requests remove test data and versions with `$expunge` |
| `validation.requests_enabled: false` | invalid samples can be stored and compared; validate explicitly with `$validate` |
| `user: "0:0"` (compose) | the image runs as nonroot and cannot write to a fresh volume |

## HAPI limits to know

- No `:identifier` modifier on reference search parameters (`subject:identifier=...` gives HAPI-2498). The sandbox adds the search parameter `subject-identifier` (`input/fsh/sandbox/`), same meaning. Documents and the API should still use the standard `subject:identifier`.
- Search parameters must have `status = active`, and apply to data stored after them until `$reindex`.
- `$lastn` needs Elasticsearch; use `_sort=-date&_count=1`.
- Deleting two resources that reference each other in one transaction fails (HAPI-0550); delete them one by one.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `upload.mjs` says server not reachable | `docker compose ... logs hapi`; first start takes minutes; use `--wait 300` |
| container exits, `AccessDeniedException /data/hapi` | keep `user: "0:0"`, or `down -v` and start again |
| `Unknown search parameter "subject-identifier"` | upload conformance again (`--only conformance`); check `SearchParameter/be-sp-observation-subject-identifier` is active |
| search returns 0 right after upload | reindex is still running: wait a few seconds |
| `$expand` fails with `HSEARCH800001` | Lucene settings missing in `belrai.yaml`; `down -v` and start again |
| a value set expands empty | the code system is indexed in the background after upload: wait a minute |
| port 8080 in use | change `"8080:8080"` to `"8081:8080"` and `server_address`, and `baseUrl` in `bruno/environments/local.bru` |
