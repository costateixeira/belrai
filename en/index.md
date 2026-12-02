# BelRAI workbench - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## BelRAI workbench

### BelRAI workbench

This is a **draft**, for discussion in the HL7 Belgium working group. It is not an HL7 Belgium publication.

This guide gathers the draft FHIR R4 artifacts for exchanging **BelRAI evaluations and their results** (scales, CAPs, screener modules) in Belgium. The artifacts are meant for [HL7 Belgium core-clinical](https://www.ehealth.fgov.be/standards/fhir/core-clinical); they use its canonical URLs.

#### The model

| | | |
| :--- | :--- | :--- |
| The evaluation | [BeBelraiAssessment](StructureDefinition-be-belrai-assessment.md) | One BelRAI evaluation of one patient: the instrument (`code`), the date, who. Groups its results with`hasMember`. |
| A result | [BeScoreResultBelrai](StructureDefinition-be-scoreresult-belrai.md) | The result of one scale, CAP or screener module. Points to its evaluation with`derivedFrom`. |

A result uses three elements:

* `code`: **which** score (`cADL`, `sBMI`), from [BeVSBelraiScore](ValueSet-be-vs-belrai-score.md);
* `value[x]`: the **number** (`valueInteger` 2, `valueQuantity` 28.5 kg/m2);
* `interpretation`: what the number **means**, as a result code (`cADL_2`), from [BeVSBelraiResult](ValueSet-be-vs-belrai-result.md).

All BelRAI codes are in one code system, [BeCSBelraiScore](CodeSystem-be-cs-belrai-score.md). Its property `kind` tells them apart (scale, cap, screener, result, instrument, cap-domain, category), and each result code points to its score through the property `score`.

The CareSet BeScoreResultBelRai V0.1 is transposed in the logical model [BeModelScoreResultBelrai](StructureDefinition-BeModelScoreResultBelrai.md), and mapped to the profile in [this ConceptMap](ConceptMap-map-be-scoreresult-belrai.md).

#### What is not core-clinical

* `BeScoreResult`, `BeVSScore` and the other score, body site and laterality artifacts are temporary copies of core-clinical, in the state the BelRAI profile needs (`BeScoreResult` from PR #177, `BeVSScore` including the BelRAI codes).
* The search parameter `subject-identifier` exists only for the HAPI FHIR sandbox, which does not support the standard `subject:identifier`.

#### Open questions

* The date: the CareSet and the CARE-01 API use a dateTime; `BeScoreResult` requires a period. For now `effectivePeriod`, with `start` = `end`.
* The history of a score: versions of one resource, or one resource per evaluation.
* The recorder: the CareSet allows the software itself; `BeExtRecorder` only a person.
* The instrument on each result, or only on the evaluation.
* The CAP domain: a code system property rather than a category, and the list of CAPs per domain.
* English labels.

The source, the design note, a HAPI FHIR sandbox and a Bruno test collection are in the [GitHub repository](https://github.com/costateixeira/belrai).

