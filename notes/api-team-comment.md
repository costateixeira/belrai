## CARE-01 BelRAI FHIR API: review of the specification and samples

Thank you for the updated specification. Much has moved in the right direction: the codes now carry the BelRAI code system, the results are standalone Observations with a subject, and they point to their evaluation with `derivedFrom`. Below are the points still open, from validating the samples against FHIR R4 and the draft profiles `BeBelraiAssessment` and `BeScoreResultBelrai`.

A design note explains the FHIR elements and why: [design note](LINK). The before/after of each change, with corrected samples that validate: [report](https://claude.ai/artifact/DxEFKYy1J5aQ7LV5mKSNJV).

### Open question: history as versions or as instances?

What should "history" of a score be?

- **A. Versions of one resource**: one Observation per patient per score, updated at each evaluation; the list is `GET /Observation/{id}/_history`.
- **B. One resource per evaluation**: the list is a search, `code=…|cADL&subject:identifier=…|<ssin>&_sort=-date`.

With A, `_history` cannot filter or sort by date or code, search only sees the latest result, evaluations need version-specific references to their results, and correcting an earlier evaluation rewrites a resource that has moved on. With B, every standard search works, but there are more resources. The design note compares both. We would like your view.

### All endpoints

1. **Labels in English.** Responses are `language: en`, but the BelRAI dictionary has English for only a few results ("Activated: possibility of improvement", "Not activated", "Body Mass Index" all fail). Can the platform supply English labels for every code, or should the API answer in nl, fr or de only?
2. **Recorder and recorded date are missing** (CareSet 1..1). Please send them as the be-core extensions `BeExtRecorder` and `BeExtRecordedDate`. `issued` is the time this version was made available, a different fact.
3. **Results have no `identifier`.** Please give each result a stable business identifier.
4. **Identifier system.** `https://api-acpt.ehealth.fgov.be//belrai/v1/evaluations` depends on the environment and has a double slash. Please use one system for all environments.
5. **Instrument.** Code it once, in the evaluation's `code`, with the code system (`…/be-cs-belrai-score|HC`). Please drop it from `method`, and use the code system's label ("Home Care", not "Home Care Assessment").
6. **Category.** Use `BelRAI` from the code system, on evaluations and results, instead of `survey` without a system.
7. **Date.** The draft profiles use `effectivePeriod` with `start` = `end`, because the generic score profile requires a period. This is still open on our side; no change needed yet.

### GET /Observation/{id}

8. **Contained results.** `sBMI` and `cADL` are contained, without identifier, subject or date, so they cannot be searched or referenced. Please return them as standalone Observations, referenced from `hasMember`. To get them in one call: `GET /Observation?_id=292&_include=Observation:has-member`.
9. **Codes without system** on `category`, `code` and `method` of the evaluation.
10. **sBMI.** `valueQuantity` without unit (add `kg/m2`), and the interpretation only as text ("Overweight") while the code `sBMI_interval_27_30` exists.
11. **Contained Patient and practitioners.** The patient can be referenced by SSIN (`subject.identifier`), the evaluator by NIHDI number; the contained resources are not needed.

### POST /Observation/history

12. **The sample is not valid JSON**: `"…/NamingSystem/ssin,` has no closing quote (three times).
13. **Bundle type.** `collection` cannot have `total` (constraint bdl-1). A paged result is `searchset`, with `search.mode` on each entry.
14. **No `fullUrl`, no `id`.** Entries need a `fullUrl`, resources an `id`; without them `derivedFrom: Observation/292` cannot be resolved and a result cannot be fetched again.
15. **Paging.** The self link is the POST URL and the criteria are in the body, so the link cannot be followed; the described `first`/`next`/`last` links are missing.
16. **Not a FHIR interaction.** `/Observation/history` is not a FHIR operation, and `_history` means versions in FHIR (see the open question). The FHIR form is `POST /Observation/_search` with a form-encoded body: `code` instead of `scoreCode`, and `subject:identifier=<ssin system>|<ssin>` instead of `patient.identifier`.
17. **`valueCoding`.** The text says CAP results are `valueCoding`, which does not exist on Observation. The sample (`valueInteger` + coded `interpretation`) is right; please align the text.
18. **Interpretation.** The text puts `system`, `code` and `display` directly in `interpretation`; they belong in `interpretation[].coding[]`, as in the sample. For `valueQuantity` the text allows only text, but the interval codes exist (`sBMI_interval_27_30`); please send the code.
19. **Instrument as text only** in `derivedFrom.display`. Fine as a display, as long as the evaluation itself carries the coded instrument.
20. **Typos**: "he total", "fullfilling".

### POST /Observation/_search

21. **No `fullUrl` and no `search.mode`** on the entries.
22. **Partial resources not marked.** Evaluations without subject, identifier and results look complete. Return them complete, or mark them `SUBSETTED` in `meta.tag`.
23. **`code` without system.**
24. **Paging links.** With `total` 25 and `_count` 20 there are 2 pages, but `previous` points to page 1 and `next` to page 3; the self link has no page; self uses `_search` and the others `GET /Observation`. FHIR's relation name is `prev`.
25. **Time zones.** 348 on 15 June is `+01:00`; Belgian summer time is `+02:00`. 292 is `+01:00` here and `+02:00` in GET.

### Consistency between samples

26. Evaluation 292 is effective 2026-04-01 (GET), 2026-01-15 (previous history sample) and 2025-03-15 (new history sample). Evaluation 348 is `AC-AA` in search and "Home Care Assessment" in history. Consistent samples would let us use them as test cases.
