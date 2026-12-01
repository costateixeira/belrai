# BelRAI results in FHIR: design note

Draft, 1 December 2026. For the CARE-01 BelRAI API team and the HL7 Belgium working group.

This note explains which FHIR elements carry a BelRAI evaluation and its results, and why. It follows CareSet BeScoreResultBelRai V0.1 and the draft profiles `BeBelraiAssessment` and `BeScoreResultBelrai` (core-clinical). Open points are marked **Open**.

## 1. Two kinds of Observation

| Resource | Profile | What it is |
|---|---|---|
| The evaluation | `BeBelraiAssessment` | One BelRAI evaluation (form) of one patient: instrument, date, who. Groups its results with `hasMember`. |
| A result | `BeScoreResultBelrai` | The result of one scale, CAP or screener module from that evaluation. Points back with `derivedFrom`. |

Each result is a resource of its own, with its own `id`, not `contained` in the evaluation. That way a result can be searched (all cADL results of a patient), referenced and corrected on its own.

## 2. Codes and numbers: three elements, three roles

All BelRAI codes are in one code system:
`https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score`.
The property `kind` tells what a code is: `scale`, `cap`, `screener`, `result`, `instrument`, `cap-domain` or `category`.

A result uses three elements, each with its own job:

| Element | Carries | Example cADL | Example sBMI |
|---|---|---|---|
| `code` | **Which** score: a scale, CAP or screener code | `cADL` | `sBMI` |
| `value[x]` | The **number** | `valueInteger: 2` | `valueQuantity: 28.5 kg/m2` |
| `interpretation` | What the number **means**: a result code | `cADL_2` "Geactiveerd op de mogelijkheid tot verbetering." | `sBMI_interval_27_30` "27-30" |

So the codes are not the score: `cADL_2` is not "the value 2", it is the coded meaning of the value 2 for cADL. In the code system each result code says which score it belongs to (property `score` = `cADL`) and which range of values it stands for (`low`, `high`). A receiver can check the result code against the number, or show the label without knowing BelRAI.

Why the number in `value[x]` and the result code in `interpretation`, also for CAPs:
- one pattern for every scale, CAP and screener module;
- the number stays searchable and can be plotted over time (`value-quantity`, trends);
- the CareSet's "Value/Score" is the number, its "Interpretation" is the meaning;
- the API's own history sample already does this (`valueInteger` + coded `interpretation`).

A CAP result could also be sent as a code in the value (`valueCodeableConcept` = `cADL_2`). That is valid FHIR, but gives two patterns. `valueCoding`, which the API text mentions, does not exist for Observation and is not valid.

Scales: `valueQuantity` with a UCUM unit when the scale has one (kg/m2), without unit otherwise; the interval code goes in `interpretation` as a code, not only as text.

The Palliative Screener has no number: no `value[x]`, only `interpretation`.

`referenceRange` (0..1) can carry the possible range of the scale. The code system already has it (`low`, `high` on the scale code).

### Labels and language

The label (`display`) of every code comes from the code system, in the language asked with `Accept-Language` and stated in `Observation.language`. The code system has nl (main), fr and de labels for every code, but **English for only a few**. A response with `language: en` therefore fails validation on most labels. **Open**: the platform supplies English labels, or the API answers in nl, fr or de only.

## 3. The instrument and the category

| | Evaluation | Result |
|---|---|---|
| `category` | `BelRAI` (code system above) | `BelRAI` |
| `code` | The instrument: `HC`, `AC-AA`, ... | The scale, CAP or screener |
| `method` | not used for the instrument | not used |

The instrument is coded once, in the evaluation's `code`. A result finds it through `derivedFrom` to its evaluation. **Open**: whether the result should also carry the instrument (the CareSet has "Instrumenttype" on the result).

The CAP domain is a fixed property of each CAP (cADL is always Functional Performance), so it belongs in the code system, not in every result. **Open**: the CAP-to-domain list is needed from the CareSet authors.

## 4. Who and when

| CareSet | FHIR | Note |
|---|---|---|
| Patient | `subject.identifier` = SSIN | system `https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin` |
| Evaluator | `performer` | a person, with NIHDI number |
| Recorder | extension `BeExtRecorder` | 1..1. **Open**: the CareSet allows the software itself, BeExtRecorder only a person. |
| Recorded date | extension `BeExtRecordedDate` | 1..1. `issued` is something else: when this version was made available. |
| Observation date | `effectivePeriod`, with `start` = `end` | **Open**: BeScoreResult requires a period; the CareSet and the API use a dateTime. Both `start` and `end` are needed: with an open start, date searches match every result and `_sort=date` cannot order them. |
| Identifier | `identifier` | stable, the same in every environment |
| Status | `status` | `final`; `entered-in-error` to withdraw |

## 5. Search and paging

A search returns a `Bundle` of type `searchset`:
- `total`, and paging links `self`, `first`, `prev`, `next`, `last`, as plain GET URLs the client can follow;
- each entry has a `fullUrl` (the address of the resource) and `search.mode` (`match`, or `include` for results added with `_include`);
- complete resources, or resources marked `SUBSETTED` in `meta.tag` when elements are left out on purpose.

Standard search parameters cover what the API needs:

| Need | FHIR |
|---|---|
| Patient by SSIN | `subject:identifier=<ssin system>|<ssin>` |
| Which score | `code=<code system>|cADL` |
| BelRAI evaluations only | `category=<code system>|BelRAI` |
| Period | `date=ge2026-01-01&date=le2026-12-31` |
| Order, page size | `_sort=-date`, `_count=10` |
| Evaluation with its results | `_id=292&_include=Observation:has-member` |

`POST /Observation/_search` with a form-encoded body is the FHIR way to keep the parameters out of the URL.

## 6. Open question: what is the history of a score?

The API calls the list of earlier results of one score "history". In FHIR there are two ways to model it.

**A. One resource per score, updated at every evaluation.** "cADL of patient X" is one Observation; each new evaluation is a new version (`PUT`), and the list is `GET /Observation/{id}/_history`.

**B. One resource per score per evaluation.** Each evaluation creates new results; the list is a search: `code=cADL`, `subject:identifier=…`, `_sort=-date`. Versions are only used to correct a result.

| | A. Versions | B. Instances |
|---|---|---|
| Matches the word "history" | yes | no, it is a search |
| What a version means in FHIR | a new evaluation | a correction of the same result |
| Filter by date, sort by date | no: `_history` only knows `_since`, `_at`, `_count` on the update time | yes: `date`, `_sort` |
| Search on earlier results (all cADL = 2 in 2026) | no: search only sees the current version | yes |
| Evaluation 292 points to its results | needs version-specific references (`Observation/x/_history/3`) | plain references |
| Correcting or withdrawing an earlier evaluation | rewrites the past of a resource that has moved on | change or `entered-in-error` that one result |
| Each result has its own identifier, `derivedFrom`, date | they change from version to version | yes |
| Latest result | read one resource | `_sort=-date&_count=1`, or `$lastn` |
| Number of resources | one per patient per score | one per evaluation per score |
| Common use in FHIR | current-state resources (Condition, AllergyIntolerance) | measurements (vital signs, lab results, scores) |

**Open**: choose A or B.
