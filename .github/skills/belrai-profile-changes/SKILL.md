---
name: belrai-profile-changes
description: Adjust the BelRAI profiles, value sets or code system safely - which file to edit, what is generated, the constraints of deriving from BeScoreResult, keeping the CareSet mapping and ConceptMap in step, and the checks to run afterwards (SUSHI, validator, server, Bruno). Use when someone wants to change a cardinality, binding, slice, extension or element of BeScoreResultBelrai or BeBelraiAssessment, add or fix BelRAI codes or labels, or regenerate the terminology.
---

# Changing the BelRAI profiles and terminology

Read `belrai-spec` first: it lists the decisions and open questions. A change that settles an open question is a working-group decision, not an edit: note it, do not make it silently.

## Which file

| Change | Edit | Then |
|---|---|---|
| cardinality, binding, slice, extension, short text of a result | `input/fsh/profiles/BeScoreResultBelrai.fsh` | checks below |
| same for the evaluation | `input/fsh/profiles/BeBelraiAssessment.fsh` | checks below |
| a code, label, property, or a BelRAI value set | `generate_codesystems.py` (and its inputs) - never the generated `.fsh` | `python generate_codesystems.py`, read `generation-report.md` |
| which profile element a CareSet element maps to | `mappings/BeModelScoreResultBelrai-be-scoreresult-belrai.csv` | `python tools/generate-conceptmaps.py` |
| the CareSet itself changed | `input/fsh/logicals/BeModelScoreResultBelrai.fsh` (transpose, do not interpret) + the CSV | both generators |
| something in BeScoreResult or BeVSScore | not here: core-clinical. Mirror the merged result in `input/fsh/core-clinical-overlay/` | checks below |

Profile files are commented element by element with the CareSet element they implement (`// Recorder - 1..1`). Keep that: put a rule under the comment of its CareSet element, and keep `*TODO*` notes for open points.

## Constraints of the parent

`BeScoreResultBelrai` has `Parent: BeScoreResult`. A child can only restrict:

- Cardinality only narrower (`0..1` to `1..1`, never `1..1` to `0..1`).
- Bindings never weaker: `BeScoreResult.code` is required to `be-vs-score`, so the child binding is required too and its value set must be inside `be-vs-score` (the overlay `BeVSScore` includes `BeVSBelraiScore`).
- Types only fewer: the parent allows only `effectivePeriod`, so the child cannot use `effectiveDateTime`. Send `effectivePeriod.start` = `effectivePeriod.end`: an open start makes `date=le...` match everything and `_sort=date` unordered (tested on HAPI).
- References only to narrower targets (`performer`: the parent also allows `BePatient`; the child does not).
- `category` repeats; the BelRAI category is a slice by value (`category[belrai]`). On core-clinical `master` the parent still binds category required to `BeVSScoreCategory`, which would block it - the overlay uses PR #177, where it is preferred.

If a change needs one of these loosened, it is a change to `BeScoreResult` in core-clinical, or a reason to stop deriving: raise it, do not work around it.

## FSH reminders

```fsh
* effectivePeriod.end 1..1 MS                        // cardinality + must support
* code from BeVSBelraiScore (required)                // binding by name
* category[capDomain] from BeVSBelraiCAPDomain (required)
* extension contains BeExtRecorder named recorder 1..1 MS
* hasMember only Reference(BeScoreResultBelrai)
* value[x] only Quantity or integer                   // restrict types (child only)
* valueQuantity.system = "http://unitsofmeasure.org"  // fixed value
* category[belrai] = BeCSBelraiScore#BelRAI           // fixed code (pattern)
```

Value set filters on a code system property need a quoted string: `* include codes from system BeCSBelraiScore where kind = "scale"` (not `#scale`).

## Checks after every change

```bash
sushi .                                   # 0 Errors
node tools/pack.mjs                       # package for the validator
java -jar validator_cli.jar fsh-generated/resources/Observation-*.json api-proposed/*.json \
     -version 4.0.1 -ig output/hl7.fhir.be.belrai-sandbox-0.1.0.tgz -tx n/a       # 0 errors
node tools/upload.mjs                     # server: conformance, examples, API samples
cd bruno && npx -y @usebruno/cli@2 run --env local     # all tests pass
```

Also check a negative case: break an example on purpose (remove a required element, use a code outside the value set) and confirm the validator reports it. A profile that accepts everything validates everything.

When the change affects examples or API samples, update `input/fsh/examples/`, `tools/make-proposed-samples.py` and, if requests change, `tools/make-bruno-collection.py`. Update the mapping CSV comment with what was decided and when.

## Moving to core-clinical

The FSH files of `input/fsh/codesystems`, `valuesets`, `logicals`, `profiles`, `examples`, `maps`, `rulesets` and `mappings/` are written for core-clinical (same canonical, same naming conventions: `BeModel*`, `Be*`, `BeVS*`, `BeCS*`, ids `be-*`). `input/fsh/core-clinical-overlay/` and `input/fsh/sandbox/` are not copied: the overlay becomes the real core-clinical change (BeVSScore include, PR #177), and the sandbox search parameter stays here.
