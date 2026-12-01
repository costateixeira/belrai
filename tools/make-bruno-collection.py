"""Generate the Bruno collection in bruno/ (requests, bodies, tests, docs).
Edit this script, not the .bru files, then run: python tools/make-bruno-collection.py
Bodies come from api-proposed/ (run tools/make-proposed-samples.py first) and GET_Observation_response.json."""
import json, pathlib, re, shutil, sys
REPO = pathlib.Path(__file__).resolve().parent.parent
sys.argv[1:] = [str(REPO)]
root = pathlib.Path(sys.argv[1]) / "bruno"
shutil.rmtree(root, ignore_errors=True)
(root / "environments").mkdir(parents=True)

CS = "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score"
EXT = "https://www.ehealth.fgov.be/standards/fhir/core/StructureDefinition/"
(root / "bruno.json").write_text(json.dumps({"version": "1", "name": "BelRAI FHIR sandbox", "type": "collection",
    "ignore": ["node_modules", ".git"]}, indent=2) + "\n", encoding="utf-8")
(root / "environments" / "local.bru").write_text("""vars {
  baseUrl: http://localhost:8080/fhir
  belraiCS: https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score
  ssinSystem: https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin
  ssin: 85010112345
  terminology: https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet
  profiles: https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition
}
""", encoding="utf-8")
(root / "collection.bru").write_text("""docs {
  # BelRAI FHIR sandbox

  Requests for the BelRAI profiles on a FHIR server (HAPI in docker/). Run them in order per folder.

  - Start the server: `docker compose -f docker/docker-compose.yml up -d`
  - Load profiles, terminology and data: `node tools/upload.mjs --wait 300`
  - Select the environment `local`.

  Patient SSIN 85010112345 has three Home Care / Acute Care evaluations (292, 348, 401) with cADL results 2, 1, 0.

  HAPI does not support the standard `subject:identifier` modifier, so these requests use the sandbox
  search parameter `subject-identifier` (same meaning). On a server that supports it, write `subject:identifier`.
}
""", encoding="utf-8")

def ind(text, n=2):
    return "\n".join((" " * n + l) if l else "" for l in text.split("\n"))

def bru(folder, seq, name, method, url, docs, tests, body=None, form=None, headers=None):
    h = {"Accept": "application/fhir+json"}
    if body is not None: h["Content-Type"] = "application/fhir+json"
    h.update(headers or {})
    kind = "json" if body is not None else ("formUrlEncoded" if form else "none")
    out = [f"meta {{\n  name: {name}\n  type: http\n  seq: {seq}\n}}\n",
           f"{method} {{\n  url: {url}\n  body: {kind}\n  auth: none\n}}\n",
           "headers {\n" + "\n".join(f"  {k}: {v}" for k, v in h.items()) + "\n}\n"]
    if body is not None:
        out.append("body:json {\n" + ind(json.dumps(body, indent=2, ensure_ascii=False)) + "\n}\n")
    if form:
        out.append("body:form-urlencoded {\n" + "\n".join(f"  {k}: {v}" for k, v in form) + "\n}\n")
    out.append("tests {\n" + ind(tests.strip()) + "\n}\n")
    out.append("docs {\n" + ind(docs.strip()) + "\n}\n")
    d = root / folder
    d.mkdir(exist_ok=True)
    slug = re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-").lower()
    (d / f"{seq:02d}-{slug}.bru").write_text("\n".join(out), encoding="utf-8")

def folder(name, seq, docs):
    d = root / name
    d.mkdir(exist_ok=True)
    (d / "folder.bru").write_text(f"meta {{\n  name: {name}\n  seq: {seq}\n}}\n\ndocs {{\n{ind(docs.strip())}\n}}\n", encoding="utf-8")

OK = 'test("200 OK", function () { expect(res.getStatus()).to.equal(200); });'
def total(n, cmp="equal"):
    return OK + f'\ntest("total {"at least " if cmp=="least" else ""}{n}", function () {{ expect(res.getBody().total).to.{"be.at.least" if cmp=="least" else cmp}({n}); }});'
def ids(lst):
    return f'\ntest("ids", function () {{ expect(res.getBody().entry.map(e => e.resource.id)).to.deep.equal({json.dumps(lst)}); }});'

PATIENT = "subject-identifier={{ssinSystem}}|{{ssin}}"

# ---------- 01 Setup ----------
F = "01 Setup"
folder(F, 1, "Check that the server is up and has the BelRAI profiles and terminology (after `node tools/upload.mjs`).")
bru(F, 1, "Server capabilities", "get", "{{baseUrl}}/metadata",
    "The CapabilityStatement: FHIR version, resources and search parameters the server supports.",
    OK + '\ntest("FHIR R4", function () { expect(res.getBody().fhirVersion).to.equal("4.0.1"); });')
bru(F, 2, "BelRAI profiles", "get", "{{baseUrl}}/StructureDefinition?url:below={{profiles}}/be-&_elements=url,name,status",
    "The core-clinical profiles loaded from the sandbox: be-scoreresult-belrai, be-belrai-assessment, be-scoreresult.",
    OK + '\ntest("BelRAI profiles present", function () { const u = res.getBody().entry.map(e => e.resource.url); expect(u.some(x => x.endsWith("be-scoreresult-belrai"))).to.be.true; expect(u.some(x => x.endsWith("be-belrai-assessment"))).to.be.true; });')
bru(F, 3, "Look up a result code", "get", "{{baseUrl}}/CodeSystem/$lookup?system={{belraiCS}}&code=cADL_2&property=kind&property=score&property=low&property=high",
    "What `cADL_2` means: its label (nl, with fr and de designations), `kind` = result, the score it belongs to (`score` = cADL) and the range of values it stands for (`low`, `high`).",
    OK + '\ntest("belongs to cADL", function () { const p = res.getBody().parameter.filter(x => x.name === "property"); const score = p.find(x => x.part.some(y => y.valueCode === "score")); expect(score.part.find(y => y.name === "value").valueCode).to.equal("cADL"); });')
bru(F, 4, "Expand the BelRAI scales", "get", "{{baseUrl}}/ValueSet/be-vs-belrai-scale/$expand?count=10",
    "The value set of scales, selected from the one code system by the property `kind` = scale.",
    OK + '\ntest("44 scales", function () { expect(res.getBody().expansion.total).to.equal(44); });')

# ---------- 02 Retrieval ----------
F = "02 Retrieval"
folder(F, 2, "Read evaluations and their results: by id, with `_include`, by `derivedFrom`, by patient.")
bru(F, 1, "Evaluation by id", "get", "{{baseUrl}}/Observation/292",
    "One BelRAI evaluation (BeBelraiAssessment). `code` is the instrument, `hasMember` points to its results.",
    OK + '\ntest("instrument HC", function () { expect(res.getBody().code.coding[0].code).to.equal("HC"); });')
bru(F, 2, "Evaluation with its results", "get", "{{baseUrl}}/Observation?_id=292&_include=Observation:has-member",
    "The evaluation and its results in one call. The evaluation has `search.mode` = match, the results `include`.\nThis replaces the contained results of the CARE-01 GET response.",
    total(1) + '\ntest("2 results included", function () { expect(res.getBody().entry.filter(e => e.search.mode === "include").length).to.equal(2); });')
bru(F, 3, "Results of an evaluation", "get", "{{baseUrl}}/Observation?derived-from=Observation/292",
    "From the other side: the results that point to evaluation 292 with `derivedFrom`.",
    total(2))
bru(F, 4, "Evaluations of a patient", "get", "{{baseUrl}}/Observation?" + PATIENT + "&code:in={{terminology}}/be-vs-belrai-instrument&_sort=-date",
    "All BelRAI evaluations of the patient, newest first. `code:in` keeps only Observations whose code is an instrument (HC, AC-AA, ...), not the results.",
    total(3) + ids(["401", "348", "292"]))
bru(F, 5, "Evaluations of a patient (POST _search)", "post", "{{baseUrl}}/Observation/_search?code:in={{terminology}}/be-vs-belrai-instrument",
    "The same search with the SSIN in a form-encoded body, so it is not in the URL. FHIR allows parameters in both the URL and the body.\n`code:in` stays in the URL because Bruno cannot send a form field whose name contains a colon.",
    total(3) + ids(["401", "348", "292"]), form=[("subject-identifier", "{{ssinSystem}}|{{ssin}}"), ("_sort", "-date")])
bru(F, 6, "A result by its identifier", "get", "{{baseUrl}}/Observation?identifier=https://api.ehealth.fgov.be/belrai/v1/fhir/scores|292-cADL",
    "Every result has a stable business identifier, the same in every environment.",
    total(1))

# ---------- 03 Evolution ----------
F = "03 Evolution of a score"
folder(F, 3, "Follow one score over time, record a new evaluation, correct a result. Run in order: request 6 adds evaluation 455, request 11 removes it again.")
CADL = "code={{belraiCS}}|cADL"
bru(F, 1, "cADL over time", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&_sort=-date",
    "The evolution of one CAP: one Observation per evaluation, newest first. Value 2, 1, 0 with their coded meaning in `interpretation`.",
    total(3) + ids(["401-cADL", "348-cADL", "292-cADL"]))
bru(F, 2, "cADL over time (POST _search)", "post", "{{baseUrl}}/Observation/_search",
    "The same, with the parameters in the body.",
    total(3), form=[("subject-identifier", "{{ssinSystem}}|{{ssin}}"), ("code", "{{belraiCS}}|cADL"), ("_sort", "-date")])
bru(F, 3, "Latest cADL", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&_sort=-date&_count=1",
    "Only the most recent result. `total` still counts all of them; the `next` link pages to the older ones.",
    OK + ids(["401-cADL"]))
bru(F, 4, "cADL in a period", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&date=ge2026-04-15&date=le2026-12-31&_sort=date",
    "Results whose effective date (`effectivePeriod.end`) is in the period, oldest first.",
    total(2) + ids(["348-cADL", "401-cADL"]))
bru(F, 5, "BMI above 25", "get", "{{baseUrl}}/Observation?" + PATIENT + "&code={{belraiCS}}|sBMI&value-quantity=gt25",
    "Search on the number itself: possible because the score is in `value[x]` and its meaning in `interpretation`.",
    total(1, "least"))
EXPUNGE = {"resourceType": "Parameters", "parameter": [
    {"name": "expungeDeletedResources", "valueBoolean": True},
    {"name": "expungePreviousVersions", "valueBoolean": True}]}
NURSE = {"identifier": {"system": "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/nihdi-professional", "value": "41234567890"}, "display": "Jan Janssens"}
def common(eff, rec):
    return {"extension": [{"url": EXT + "be-ext-recorder", "valueReference": NURSE},
                          {"url": EXT + "be-ext-recorded-date", "valueDateTime": rec}],
            "status": "final", "category": [{"coding": [{"system": CS, "code": "BelRAI", "display": "BelRAI"}]}]}
def evaluation(i, eff, rec, members):
    c = common(eff, rec)
    return {"resourceType": "Observation", "id": i, "language": "nl", "extension": c["extension"],
            "identifier": [{"system": "https://api.ehealth.fgov.be/belrai/v1/fhir/evaluations", "value": i}],
            "status": "final", "category": c["category"],
            "code": {"coding": [{"system": CS, "code": "HC", "display": "Home Care"}]},
            "subject": {"identifier": {"system": "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin", "value": "85010112345"}},
            "effectivePeriod": {"start": eff, "end": eff}, "issued": rec, "performer": [NURSE],
            "hasMember": [{"reference": f"Observation/{m}"} for m in members]}
def cadl(i, ev, eff, rec, v, rc, rd, status="final"):
    c = common(eff, rec)
    return {"resourceType": "Observation", "id": i, "language": "nl", "extension": c["extension"],
            "identifier": [{"system": "https://api.ehealth.fgov.be/belrai/v1/fhir/scores", "value": i}],
            "status": status, "category": c["category"],
            "code": {"coding": [{"system": CS, "code": "cADL", "display": "Activiteiten van het dagelijks leven (ADL)"}]},
            "subject": {"identifier": {"system": "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin", "value": "85010112345"}},
            "effectivePeriod": {"start": eff, "end": eff}, "issued": rec, "performer": [NURSE],
            "valueInteger": v, "interpretation": [{"coding": [{"system": CS, "code": rc, "display": rd}]}],
            "derivedFrom": [{"reference": f"Observation/{ev}", "display": "Home Care"}]}
E455 = evaluation("455", "2026-11-20T10:00:00+01:00", "2026-11-20T16:00:00+01:00", ["455-cADL"])
C455 = cadl("455-cADL", "455", "2026-11-20T10:00:00+01:00", "2026-11-20T16:00:00+01:00", 1, "cADL_1", "Geactiveerd om achteruitgang te voorkomen.")
tx = {"resourceType": "Bundle", "type": "transaction", "entry": [
    {"fullUrl": "Observation/455", "resource": E455, "request": {"method": "PUT", "url": "Observation/455"}},
    {"fullUrl": "Observation/455-cADL", "resource": C455, "request": {"method": "PUT", "url": "Observation/455-cADL"}}]}
bru(F, 6, "Record a new evaluation", "post", "{{baseUrl}}",
    "A new Home Care evaluation (455, 20 November 2026) with its cADL result, in one transaction. cADL goes back up to 1: activated to prevent decline.",
    OK + '\ntest("2 resources written", function () { expect(res.getBody().entry.length).to.equal(2); });', body=tx)
bru(F, 7, "cADL over time, with the new evaluation", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&_sort=-date",
    "Four results now: 1, 0, 1, 2 from newest to oldest.",
    total(4) + ids(["455-cADL", "401-cADL", "348-cADL", "292-cADL"]))
bru(F, 8, "Withdraw a wrong result", "put", "{{baseUrl}}/Observation/455-cADL",
    "The result was recorded by mistake: the same resource, now with `status` = entered-in-error. This makes a new version of 455-cADL; it does not delete it.",
    OK + '\ntest("version 2", function () { expect(res.getBody().meta.versionId).to.equal("2"); });',
    body=cadl("455-cADL", "455", "2026-11-20T10:00:00+01:00", "2026-11-20T16:00:00+01:00", 1, "cADL_1", "Geactiveerd om achteruitgang te voorkomen.", status="entered-in-error"))
bru(F, 9, "Versions of the withdrawn result", "get", "{{baseUrl}}/Observation/455-cADL/_history",
    "In FHIR, versions are corrections of the same result: version 1 final, version 2 entered-in-error.",
    total(2) + '\ntest("newest version withdrawn", function () { expect(res.getBody().entry[0].resource.status).to.equal("entered-in-error"); });')
bru(F, 10, "cADL over time, valid results only", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&status=final&_sort=-date",
    "Leave out withdrawn results with `status=final`.",
    total(3) + ids(["401-cADL", "348-cADL", "292-cADL"]))
bru(F, 11, "Delete result 455-cADL", "delete", "{{baseUrl}}/Observation/455-cADL",
    "Clean up: delete the result of evaluation 455 (one request per resource: HAPI refuses both in one transaction).", OK)
bru(F, 12, "Delete evaluation 455", "delete", "{{baseUrl}}/Observation/455", "Clean up: delete evaluation 455.", OK)
bru(F, 13, "Expunge evaluation 455", "post", "{{baseUrl}}/Observation/$expunge",
    "HAPI only: remove the deleted resources and their versions for good, so the folder can be run again from version 1.",
    OK, body=EXPUNGE)

# ---------- 04 History options ----------
F = "04 History as versions (option A)"
folder(F, 4, """The open question: is the history of a score a list of versions of one resource (A) or a list of resources (B, folder 05)?
This folder tries A: one Observation "cADL of the patient", updated at every evaluation. Compare what a client can still do.""")
def a_version(v, ev, eff, rec, rc, rd):
    r = cadl("patient-85010112345-cADL", ev, eff, rec, v, rc, rd)
    r["identifier"] = [{"system": "https://api.ehealth.fgov.be/belrai/v1/fhir/scores", "value": "patient-85010112345-cADL"}]
    return r
R = {0: "Niet geactiveerd: het herstellen of het behouden van de functionele status om een ADL-terugval te voorkomen is geen prioriteit.",
     1: "Geactiveerd om achteruitgang te voorkomen.", 2: "Geactiveerd op de mogelijkheid tot verbetering."}
for n, (v, ev, eff, rec) in enumerate([(2, "292", "2026-04-01T09:00:00+02:00", "2026-04-02T10:15:00+02:00"),
                                       (1, "348", "2026-04-20T14:30:00+02:00", "2026-04-21T08:45:00+02:00"),
                                       (0, "401", "2026-08-10T10:00:00+02:00", "2026-08-11T09:30:00+02:00")], start=1):
    bru(F, n, f"Evaluation {ev} updates the cADL resource", "put", "{{baseUrl}}/Observation/patient-85010112345-cADL",
        f"Evaluation {ev}: the one cADL resource of the patient gets value {v}. Version {n}.",
        'test("200 or 201", function () { expect([200, 201]).to.include(res.getStatus()); });' + f'\ntest("version {n}", function () {{ expect(res.getBody().meta.versionId).to.equal("{n}"); }});',
        body=a_version(v, ev, eff, rec, f"cADL_{v}", R[v]))
bru(F, 4, "History of the cADL resource", "get", "{{baseUrl}}/Observation/patient-85010112345-cADL/_history",
    "The three evaluations as three versions. `_history` can only page and filter on the update time (`_since`, `_at`), not on the effective date or the value.",
    total(3))
bru(F, 5, "Search the April result", "get", "{{baseUrl}}/Observation?_id=patient-85010112345-cADL&date=le2026-04-30",
    "Search only sees the current version (August), so the April result is not found. With option B (folder 05, request 3) it is.",
    total(0))
bru(F, 6, "Clean up option A", "delete", "{{baseUrl}}/Observation/patient-85010112345-cADL",
    "Remove the option A resource.", OK)
bru(F, 7, "Expunge option A", "post", "{{baseUrl}}/Observation/$expunge",
    "HAPI only: remove the deleted resource and its versions for good, so the folder can be run again from version 1.",
    OK, body=EXPUNGE)

# ---------- 05 History as instances (option B) ----------
F = "05 History as instances (option B)"
folder(F, 5, """The other answer to the open question: one Observation per evaluation (as loaded: 292-cADL, 348-cADL, 401-cADL).
The history of a score is a search; versions of a resource are kept for corrections of that one result (folder 03, requests 8-9).
Same questions as option A (folder 04), read-only: nothing to clean up.""")
bru(F, 1, "History of the cADL score", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&_sort=-date",
    "The history is a search: every cADL result of the patient, newest first. Compare option A, request 4 (`_history`).",
    total(3) + ids(["401-cADL", "348-cADL", "292-cADL"]))
bru(F, 2, "History of the cADL score (POST _search)", "post", "{{baseUrl}}/Observation/_search",
    "The FHIR form of the CARE-01 `POST /Observation/history`: the same search with the criteria in a form-encoded body (`code` for `scoreCode`, the subject identifier for `patient.identifier`).",
    total(3) + ids(["401-cADL", "348-cADL", "292-cADL"]), form=[("subject-identifier", "{{ssinSystem}}|{{ssin}}"), ("code", "{{belraiCS}}|cADL"), ("_sort", "-date")])
bru(F, 3, "Search the April results", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&date=ge2026-04-01&date=le2026-04-30&_sort=date",
    "Every result keeps its own effective date, so a date search finds the April results. With option A (folder 04, request 5) it finds nothing.",
    total(2) + ids(["292-cADL", "348-cADL"]))
bru(F, 4, "cADL on 1 May", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&date=le2026-05-01&_sort=-date&_count=1",
    "The score as it was on a given day: the newest result on or before that date.",
    OK + ids(["348-cADL"]))
bru(F, 5, "History with the evaluations", "get", "{{baseUrl}}/Observation?" + PATIENT + "&" + CADL + "&_sort=-date&_include=Observation:derived-from",
    "Each result still points to the evaluation it came from (`derivedFrom`), so the evaluations come along in the same call. With option A only the latest evaluation is referenced.",
    total(3) + '\ntest("3 evaluations included", function () { expect(res.getBody().entry.filter(e => e.search.mode === "include").map(e => e.resource.id).sort()).to.deep.equal(["292", "348", "401"]); });')
bru(F, 6, "Versions of one result", "get", "{{baseUrl}}/Observation/292-cADL/_history",
    "With option B, `_history` of a result lists its corrections only, not other evaluations: every version is about evaluation 292.",
    OK + '\ntest("all versions from evaluation 292", function () { expect(res.getBody().entry.every(e => e.resource.derivedFrom[0].reference === "Observation/292")).to.be.true; });')

# ---------- 06 Validation ----------
F = "06 Validation"
folder(F, 6, "Check resources against the BelRAI profiles with `$validate`. The response is an OperationOutcome; errors have severity `error`.")
VTEST = 'test("no errors", function () { expect(res.getBody().issue.filter(i => i.severity === "error" || i.severity === "fatal").map(i => i.diagnostics)).to.deep.equal([]); });'
ETEST = 'test("errors found", function () { expect(res.getBody().issue.filter(i => i.severity === "error").length).to.be.above(0); });'
prop = json.load(open(pathlib.Path(sys.argv[1]) / "api-proposed" / "get-include-after.json", encoding="utf-8"))
res_by_id = {e["resource"]["id"]: e["resource"] for e in prop["entry"]}
bru(F, 1, "Validate a result", "post", "{{baseUrl}}/Observation/$validate?profile={{profiles}}/be-scoreresult-belrai",
    "A cADL result as proposed for the API. Expected: no errors.", OK + "\n" + VTEST, body=res_by_id["292-cADL"])
bru(F, 2, "Validate an evaluation", "post", "{{baseUrl}}/Observation/$validate?profile={{profiles}}/be-belrai-assessment",
    "An evaluation as proposed for the API. Expected: no errors (references to its results are not resolved by $validate).", OK + "\n" + VTEST, body=res_by_id["292"])
orig = json.load(open(pathlib.Path(sys.argv[1]) / "GET_Observation_response.json", encoding="utf-8"))
c = [x for x in orig["contained"] if x["id"] == "cADL"][0]
c = {k: v for k, v in c.items() if k != "id"}
bru(F, 3, "Validate the current API result", "post", "{{baseUrl}}/Observation/$validate?profile={{profiles}}/be-scoreresult-belrai",
    "The cADL result as the CARE-01 GET response sends it today (contained). Expected: errors (no identifier, subject, date, recorder, recorded date; English display).",
    ETEST, body=c)
print("bruno collection written:", sum(1 for _ in root.rglob("*.bru")), "files")
