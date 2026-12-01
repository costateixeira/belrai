---
name: belrai-workflows
description: Test the key BelRAI FHIR workflows on the sandbox server with the Bruno collection - retrieving an evaluation with its results, following the evolution of a score over time, recording and correcting results, the two history options (versions of one resource, or one resource per evaluation), and validation - and add new requests or tests. Use when someone wants to try, demo or test BelRAI requests, run the collection in the Bruno app, from the command line or CI, or add a workflow.
---

# BelRAI workflows with Bruno

[Bruno](https://www.usebruno.com) is an open-source API client that stores requests as plain files (`bruno/**/*.bru`), so they live in git next to the specification.

## Run

1. Server up and loaded: see `belrai-sandbox-server` (`docker compose ... up -d`, `sushi .`, `node tools/upload.mjs --wait 300`).
2. Desktop app:
   1. Install Bruno from https://www.usebruno.com/downloads (Windows: `winget install Bruno.Bruno`; macOS: `brew install bruno`).
   2. In Bruno, **Open Collection** (welcome screen, or the `…` menu next to Collections) and choose the `bruno/` folder of this repository.
   3. In the environment dropdown at the top right ("No Environment"), choose **local**.
   4. Run **01 Setup** first, then the other folders in order:
      - a whole folder or the collection: right-click it, **Run**, then **Run Collection** / **Run Folder**. The runner lists each request with its tests; click one to see the request and the response.
      - one request: open it and press **Ctrl+Enter** (macOS: Cmd+Enter). The **Tests** tab shows what passed, the **Docs** tab explains the request.
   After a server reload (`upload.mjs`), run 01 Setup again before the rest.
3. Command line (no install, Node 18+):
   ```bash
   cd bruno
   npx -y @usebruno/cli@2 run --env local                       # whole collection
   npx -y @usebruno/cli@2 run "03 Evolution of a score" --env local
   ```
   Expected: `39 Passed`, `84/84` tests. The collection can be run again: the folders that write data clean up after themselves.

## What the folders show

| Folder | Workflow | Key FHIR |
|---|---|---|
| 01 Setup | server, profiles, `$lookup` of a result code, `$expand` of the scales | `CodeSystem/$lookup`, `ValueSet/$expand` |
| 02 Retrieval | an evaluation, with its results in one call, results by evaluation, evaluations of a patient (GET and POST) | `_include=Observation:has-member`, `derived-from`, `code:in`, `POST _search` |
| 03 Evolution of a score | cADL over time, latest, in a period, BMI > 25; record evaluation 455; withdraw a wrong result; only valid results; clean up | `_sort=-date`, `_count=1`, `date=ge..&date=le..`, `value-quantity`, transaction, `entered-in-error`, `_history`, `status=final` |
| 04 History as versions (option A) | one cADL resource updated per evaluation; shows that search no longer finds the April result | `PUT` versions, `/_history` |
| 05 History as instances (option B) | one cADL resource per evaluation (as loaded): the history as a search, the April results, the score on a given day, the evaluations included; `_history` of a result holds only its corrections | `_sort=-date`, `date=ge..&date=le..`, `_count=1`, `_include=Observation:derived-from`, `POST _search` |
| 06 Validation | a proposed result and evaluation (no errors), today's API result (errors) | `$validate?profile=` |

Variables (`bruno/environments/local.bru`): `baseUrl`, `belraiCS`, `ssinSystem`, `ssin`, `terminology`, `profiles`. For another server, add an environment file (e.g. `acceptance.bru`) with another `baseUrl`.

Patient search uses the sandbox parameter `subject-identifier` because HAPI lacks `subject:identifier` (see `belrai-sandbox-server`).

## Add or change a request

The `.bru` files are generated: edit `tools/make-bruno-collection.py`, then

```bash
python tools/make-proposed-samples.py      # if request bodies come from api-proposed/
python tools/make-bruno-collection.py
cd bruno && npx -y @usebruno/cli@2 run --env local
```

In the script, `bru(folder, seq, name, method, url, docs, tests, body=..., form=[...])` writes one request; `total(n)`, `ids([...])`, `OK` build common tests (Chai `expect`, `res.getStatus()`, `res.getBody()`). Requests that write data need a clean-up request (DELETE one resource per request, then `POST Observation/$expunge`).

Bruno cannot send a form field whose name contains a colon (`code:in`): put such parameters in the URL of a `POST _search`; FHIR allows both.

## Capture requests and responses

`node tools/capture.mjs` runs the collection and writes every request (`.http`) and response (`.response.json`) to `api-examples/`, with an index `api-examples/README.md`. Use it for specification pages, tickets, or the package (`belrai-package`).
