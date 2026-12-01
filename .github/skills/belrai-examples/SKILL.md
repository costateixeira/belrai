---
name: belrai-examples
description: Install SUSHI and write new BelRAI example instances in FSH (evaluations, scale, CAP and screener results), build and validate them, and load them on the sandbox server. Also covers the proposed API response samples. Use when someone needs more or different BelRAI examples, test data, or asks how to install or run SUSHI.
---

# Creating BelRAI examples with SUSHI

## Install SUSHI

SUSHI turns FSH (FHIR Shorthand) into FHIR JSON. It needs Node.js 18 or later (`node --version`; install from https://nodejs.org).

```bash
npm install -g fsh-sushi
sushi --version          # SUSHI v3.x
sushi .                  # from the repository root: writes fsh-generated/resources/*.json
```

The first build downloads the dependency packages (hl7.fhir.r4.core, hl7.fhir.be.core 2.2.0) into `~/.fhir/packages`. A build must end with `0 Errors`; the one warning about `FSHOnly` is expected.

Editor support: the VS Code extension "FHIR Shorthand" (MITRE) gives syntax colouring and snippets.

## Where examples go

- `input/fsh/examples/belrai.fsh`: the SUSHI examples. Add new files next to it (`input/fsh/examples/*.fsh`); SUSHI reads every `.fsh` under `input/fsh`.
- Use a patient and identifiers that do not collide with the API samples (SSIN `85010112345`, evaluations 292, 348, 401, 455), or the Bruno tests that count results will fail.

## Pattern: one evaluation with results

```fsh
RuleSet: Evaluation155(eff, rec)
* status = #final
* category[belrai] = BeCSBelraiScore#BelRAI
* subject.identifier.system = "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin"
* subject.identifier.value = "92030412345"
* effectivePeriod.start = "{eff}"
* effectivePeriod.end = "{eff}"
* extension[recordedDate].valueDateTime = "{rec}"
* extension[recorder].valueReference.identifier.system = "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/nihdi-professional"
* extension[recorder].valueReference.identifier.value = "41234567890"
* performer.identifier.system = "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/nihdi-professional"
* performer.identifier.value = "41234567890"

Instance: belrai-155
InstanceOf: BeBelraiAssessment
Usage: #example
Title: "BelRAI evaluation 155 (home care)"
* insert Evaluation155(2026-05-02T10:00:00+02:00, 2026-05-02T15:00:00+02:00)
* identifier.system = "https://api.ehealth.fgov.be/belrai/v1/fhir/evaluations"
* identifier.value = "155"
* code = BeCSBelraiScore#HC
* hasMember[0] = Reference(belrai-155-cFALLS)

Instance: belrai-155-cFALLS
InstanceOf: BeScoreResultBelrai
Usage: #example
Title: "CAP falls, triggered"
* insert Evaluation155(2026-05-02T10:00:00+02:00, 2026-05-02T15:00:00+02:00)
* identifier.system = "https://api.ehealth.fgov.be/belrai/v1/fhir/scores"
* identifier.value = "155-cFALLS"
* category[capDomain] = BeCSBelraiScore#FunctionalPerformance
* code = BeCSBelraiScore#cFALLS
* valueInteger = 1
* interpretation = BeCSBelraiScore#cFALLS_1
* derivedFrom = Reference(belrai-155)
```

Rules that keep examples valid:

- **Which code?** Look it up in `input/fsh/codesystems/BeCSBelraiScore.fsh` (search `* #cFALLS`). Its `kind` property says whether it is a score (`scale`, `cap`, `screener`) or a `result`; a result's `score` property names its score.
- **Value type**: scales `valueQuantity` (with a UCUM unit when there is one: `28.5 'kg/m2'`) or `valueInteger`; CAPs `valueInteger` (the trigger level); the Palliative Screener has no value.
- **Interpretation**: the result code whose `score` is your code and whose `low`..`high` contains the value (`cADL_2` for cADL 2; `sBMI_interval_27_30` for BMI 28.5).
- **Date**: `effectivePeriod.start` = `effectivePeriod.end` (see `belrai-spec`, open question on dates).
- **Displays**: SUSHI fills none; if you add one, copy the Dutch display from the code system exactly. A wrong display is a validation error.
- Recorder and recorded date are required on both profiles.

## Validate

1. On the server (after `node tools/upload.mjs --only conformance`):
   `POST http://localhost:8080/fhir/Observation/$validate?profile=https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-scoreresult-belrai` with the JSON from `fsh-generated/resources/` as body (Bruno folder `05 Validation` has ready requests).
2. With the HL7 validator (Java 17+, `validator_cli.jar` from https://github.com/hapifhir/org.hl7.fhir.core/releases):
   ```bash
   node tools/pack.mjs
   java -jar validator_cli.jar fsh-generated/resources/Observation-belrai-155-cFALLS.json -version 4.0.1 -ig output/hl7.fhir.be.belrai-sandbox-0.1.0.tgz -tx n/a
   ```
   `-tx n/a` skips the terminology server: SNOMED and UCUM codes are then only warned about.

Then load them: `node tools/upload.mjs --only examples`.

## Proposed API samples

`api-proposed/*.json` are complete API responses (searchset Bundles) built by `tools/make-proposed-samples.py`. To add a case, edit that script, run `python tools/make-proposed-samples.py`, then `node tools/upload.mjs --only api`. Keep them consistent with the Bruno tests (`belrai-workflows`).
