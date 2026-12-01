---
name: belrai-spec
description: How the BelRAI FHIR specification in this repository is set up - the two Observation profiles, the single BelRAI code system, where every file comes from, what is generated and must not be edited by hand, and the open design questions. Use first, whenever a question or task touches the BelRAI profiles, codes, examples, mappings or the CARE-01 BelRAI API.
---

# BelRAI specification: how it is set up

The draft FHIR R4 specification for exchanging BelRAI evaluations and their results (scales, CAPs, screener modules) in Belgium. The artifacts will live in HL7 Belgium **core-clinical**; this repository is the workbench where they are drafted, tested and explained. Canonical base: `https://www.ehealth.fgov.be/standards/fhir/core-clinical`.

## The model in one picture

```
Observation (BeBelraiAssessment)                 one BelRAI evaluation of one patient
  category = BelRAI         code = instrument (HC, AC-AA, ...)
  subject.identifier = SSIN, performer, recorder + recordedDate extensions, effectivePeriod
  hasMember ──────────────┐
                          ▼
Observation (BeScoreResultBelrai)                one result: a scale, CAP or screener module
  category = BelRAI         code = which score (cADL, sBMI, aMAPLE, scr_02)
  value[x] = the number     (valueInteger 2, valueQuantity 28.5 kg/m2)
  interpretation = what the number means, as a result code (cADL_2, sBMI_interval_27_30)
  derivedFrom ──► the evaluation
```

Three elements, three roles: `code` says **which** score, `value[x]` holds the **number**, `interpretation` holds the coded **meaning**. `cADL_2` is not "the value 2"; it is the meaning of 2 for cADL. Each result code knows its score and range through code system properties (`score`, `low`, `high`).

## One code system

`BeCSBelraiScore` (`.../CodeSystem/be-cs-belrai-score`) holds every BelRAI code. The property `kind` tells them apart: `scale`, `cap`, `screener`, `result`, `instrument`, `cap-domain`, `category`. Value sets select by `kind`:

| Value set | Contains |
|---|---|
| `BeVSBelraiScore` | scales + CAPs + screeners (+ Palliative Screener): `Observation.code` of a result |
| `BeVSBelraiResult` | result codes: `interpretation` |
| `BeVSBelraiInstrument` | instruments: `code` of an evaluation |
| `BeVSBelraiScale`, `BeVSBelraiCAP`, `BeVSBelraiScreener`, `BeVSBelraiCAPDomain` | subsets |

Labels: Dutch is the main display; French and German are designations; English exists for only a few codes.

## Repository map

| Path | What | Edit? |
|---|---|---|
| `common_translations_3.2.0.json` | BelRAI platform dictionary: the source of codes and labels | no (source) |
| `careset-codes.csv` | codes extracted from CareSet BeScoreResultBelRai V0.1 (`extract_careset.py`) | regenerate |
| `generate_codesystems.py` | builds the code system and the BelRAI value sets | yes |
| `input/fsh/codesystems/BeCSBelraiScore.fsh`, `input/fsh/valuesets/BeVSBelrai*.fsh` | **generated** by `generate_codesystems.py` | never by hand |
| `input/fsh/logicals/BeModelScoreResultBelrai.fsh` | logical model: the CareSet transposed, element by element | yes, only to follow the CareSet |
| `input/fsh/profiles/` | `BeScoreResultBelrai` (parent `BeScoreResult`), `BeBelraiAssessment` (parent `Observation`) | yes |
| `input/fsh/valuesets/BeVSObservationStatusBelrai.fsh` | final, entered-in-error | yes |
| `input/fsh/examples/belrai.fsh` | SUSHI examples (patient SSIN 92030412345) | yes |
| `mappings/*.csv` | model-to-profile mapping, one row per CareSet element | yes |
| `input/fsh/maps/` | **generated** ConceptMap (`python tools/generate-conceptmaps.py`) | never by hand |
| `input/fsh/core-clinical-overlay/` | temporary copies of core-clinical artifacts the profile depends on (see its README) | only to follow core-clinical |
| `input/fsh/sandbox/` | sandbox-only artifacts (search parameter `subject-identifier`) | yes; never to core-clinical |
| `api-proposed/` | corrected CARE-01 API responses (patient SSIN 85010112345), **generated** by `tools/make-proposed-samples.py` | via the script |
| `GET_*.json`, `POST_*.json`, `CARE-01+BelRAI+FHIR+API.doc` | the API team's documentation and samples, as received | no |
| `notes/` | design note, review comment for the API team | yes |
| `bruno/` | Bruno collection, **generated** by `tools/make-bruno-collection.py` | via the script |
| `api-examples/` | captured requests and responses (`node tools/capture.mjs`) | regenerate |
| `docker/` | HAPI FHIR sandbox server | yes |
| `sushi-config.yaml` | standalone SUSHI project (`FSHOnly`), depends on `hl7.fhir.be.core` 2.2.0 | yes |

## Design decisions (keep them)

- One code system for all BelRAI codes, not one per score.
- `BeScoreResultBelrai` derives from core-clinical `BeScoreResult`; `BeScoreResult` itself is not changed for BelRAI. Deriving needs two core-clinical changes, carried in the overlay: `BeVSScore` includes `BeVSBelraiScore`, and the `category` binding of `BeScoreResult` is preferred (PR #177).
- Because the parent binds `code` required, the child binding is required too (a child cannot weaken a binding).
- Results are standalone Observations, not `contained`.
- A CAP result is a number in `value[x]` plus a result code in `interpretation`. `valueCoding` does not exist on Observation.
- Recorder and recorded date are the be-core extensions `BeExtRecorder` and `BeExtRecordedDate`; `issued` is a different fact.

## Open questions (do not settle them silently)

- **Date**: CareSet and API use a dateTime; `BeScoreResult` requires a period. For now `effectivePeriod`, with `start` = `end` (an open start breaks date search and `_sort=date`).
- **History of a score**: versions of one resource (A) or one resource per evaluation (B)? The samples use B. See `notes/belrai-api-design-note.md` and the Bruno folders 03 and 04.
- Recorder: the CareSet allows the software itself, `BeExtRecorder` only a person.
- Instrument on each result, or only on the evaluation.
- CAP domain: a code system property rather than a category slice; the CAP-to-domain list is missing.
- English labels.

## Related skills

`belrai-sandbox-server` (run a server), `belrai-examples` (write instances), `belrai-workflows` (Bruno), `belrai-profile-changes` (change profiles or codes), `belrai-package` (build a package with request/response examples).
