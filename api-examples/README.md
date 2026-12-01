# BelRAI API examples

Captured 2026-12-01 from the Bruno collection, environment `local`.


## 01 Setup

| Request | Status | Tests |
|---|---|---|
| [Server capabilities](01%20Setup/01-server-capabilities.http): `GET /metadata` | [200](01%20Setup/01-server-capabilities.response.json) | 2/2 |
| [BelRAI profiles](01%20Setup/02-belrai-profiles.http): `GET /StructureDefinition?url:below=https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-&_elements=url,name,status` | [200](01%20Setup/02-belrai-profiles.response.json) | 2/2 |
| [Look up a result code](01%20Setup/03-look-up-a-result-code.http): `GET /CodeSystem/$lookup?system=https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score&code=cADL_2&property=kind&property=score&p` | [200](01%20Setup/03-look-up-a-result-code.response.json) | 2/2 |
| [Expand the BelRAI scales](01%20Setup/04-expand-the-belrai-scales.http): `GET /ValueSet/be-vs-belrai-scale/$expand?count=10` | [200](01%20Setup/04-expand-the-belrai-scales.response.json) | 2/2 |

## 02 Retrieval

| Request | Status | Tests |
|---|---|---|
| [Evaluation by id](02%20Retrieval/01-evaluation-by-id.http): `GET /Observation/292` | [200](02%20Retrieval/01-evaluation-by-id.response.json) | 2/2 |
| [Evaluation with its results](02%20Retrieval/02-evaluation-with-its-results.http): `GET /Observation?_id=292&_include=Observation:has-member` | [200](02%20Retrieval/02-evaluation-with-its-results.response.json) | 3/3 |
| [Results of an evaluation](02%20Retrieval/03-results-of-an-evaluation.http): `GET /Observation?derived-from=Observation/292` | [200](02%20Retrieval/03-results-of-an-evaluation.response.json) | 2/2 |
| [Evaluations of a patient](02%20Retrieval/04-evaluations-of-a-patient.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code:in=https://www.ehealth.fgov.be/standards/` | [200](02%20Retrieval/04-evaluations-of-a-patient.response.json) | 3/3 |
| [Evaluations of a patient (POST _search)](02%20Retrieval/05-evaluations-of-a-patient-post-search.http): `POST /Observation/_search?code:in=https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-instrument` | [200](02%20Retrieval/05-evaluations-of-a-patient-post-search.response.json) | 3/3 |
| [A result by its identifier](02%20Retrieval/06-a-result-by-its-identifier.http): `GET /Observation?identifier=https://api.ehealth.fgov.be/belrai/v1/fhir/scores\|292-cADL` | [200](02%20Retrieval/06-a-result-by-its-identifier.response.json) | 2/2 |

## 03 Evolution of a score

| Request | Status | Tests |
|---|---|---|
| [cADL over time](03%20Evolution%20of%20a%20score/01-cadl-over-time.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](03%20Evolution%20of%20a%20score/01-cadl-over-time.response.json) | 3/3 |
| [cADL over time (POST _search)](03%20Evolution%20of%20a%20score/02-cadl-over-time-post-search.http): `POST /Observation/_search` | [200](03%20Evolution%20of%20a%20score/02-cadl-over-time-post-search.response.json) | 2/2 |
| [Latest cADL](03%20Evolution%20of%20a%20score/03-latest-cadl.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](03%20Evolution%20of%20a%20score/03-latest-cadl.response.json) | 2/2 |
| [cADL in a period](03%20Evolution%20of%20a%20score/04-cadl-in-a-period.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](03%20Evolution%20of%20a%20score/04-cadl-in-a-period.response.json) | 3/3 |
| [BMI above 25](03%20Evolution%20of%20a%20score/05-bmi-above-25.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](03%20Evolution%20of%20a%20score/05-bmi-above-25.response.json) | 2/2 |
| [Record a new evaluation](03%20Evolution%20of%20a%20score/06-record-a-new-evaluation.http): `POST ` | [200](03%20Evolution%20of%20a%20score/06-record-a-new-evaluation.response.json) | 2/2 |
| [cADL over time, with the new evaluation](03%20Evolution%20of%20a%20score/07-cadl-over-time-with-the-new-evaluation.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](03%20Evolution%20of%20a%20score/07-cadl-over-time-with-the-new-evaluation.response.json) | 3/3 |
| [Withdraw a wrong result](03%20Evolution%20of%20a%20score/08-withdraw-a-wrong-result.http): `PUT /Observation/455-cADL` | [200](03%20Evolution%20of%20a%20score/08-withdraw-a-wrong-result.response.json) | 2/2 |
| [Versions of the withdrawn result](03%20Evolution%20of%20a%20score/09-versions-of-the-withdrawn-result.http): `GET /Observation/455-cADL/_history` | [200](03%20Evolution%20of%20a%20score/09-versions-of-the-withdrawn-result.response.json) | 3/3 |
| [cADL over time, valid results only](03%20Evolution%20of%20a%20score/10-cadl-over-time-valid-results-only.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](03%20Evolution%20of%20a%20score/10-cadl-over-time-valid-results-only.response.json) | 3/3 |
| [Delete result 455-cADL](03%20Evolution%20of%20a%20score/11-delete-result-455-cadl.http): `DELETE /Observation/455-cADL` | [200](03%20Evolution%20of%20a%20score/11-delete-result-455-cadl.response.json) | 1/1 |
| [Delete evaluation 455](03%20Evolution%20of%20a%20score/12-delete-evaluation-455.http): `DELETE /Observation/455` | [200](03%20Evolution%20of%20a%20score/12-delete-evaluation-455.response.json) | 1/1 |
| [Expunge evaluation 455](03%20Evolution%20of%20a%20score/13-expunge-evaluation-455.http): `POST /Observation/$expunge` | [200](03%20Evolution%20of%20a%20score/13-expunge-evaluation-455.response.json) | 1/1 |

## 04 History as versions (option A)

| Request | Status | Tests |
|---|---|---|
| [Evaluation 292 updates the cADL resource](04%20History%20as%20versions%20(option%20A)/01-evaluation-292-updates-the-cadl-resource.http): `PUT /Observation/patient-85010112345-cADL` | [201](04%20History%20as%20versions%20(option%20A)/01-evaluation-292-updates-the-cadl-resource.response.json) | 2/2 |
| [Evaluation 348 updates the cADL resource](04%20History%20as%20versions%20(option%20A)/02-evaluation-348-updates-the-cadl-resource.http): `PUT /Observation/patient-85010112345-cADL` | [200](04%20History%20as%20versions%20(option%20A)/02-evaluation-348-updates-the-cadl-resource.response.json) | 2/2 |
| [Evaluation 401 updates the cADL resource](04%20History%20as%20versions%20(option%20A)/03-evaluation-401-updates-the-cadl-resource.http): `PUT /Observation/patient-85010112345-cADL` | [200](04%20History%20as%20versions%20(option%20A)/03-evaluation-401-updates-the-cadl-resource.response.json) | 2/2 |
| [History of the cADL resource](04%20History%20as%20versions%20(option%20A)/04-history-of-the-cadl-resource.http): `GET /Observation/patient-85010112345-cADL/_history` | [200](04%20History%20as%20versions%20(option%20A)/04-history-of-the-cadl-resource.response.json) | 2/2 |
| [Search the April result](04%20History%20as%20versions%20(option%20A)/05-search-the-april-result.http): `GET /Observation?_id=patient-85010112345-cADL&date=le2026-04-30` | [200](04%20History%20as%20versions%20(option%20A)/05-search-the-april-result.response.json) | 2/2 |
| [Clean up option A](04%20History%20as%20versions%20(option%20A)/06-clean-up-option-a.http): `DELETE /Observation/patient-85010112345-cADL` | [200](04%20History%20as%20versions%20(option%20A)/06-clean-up-option-a.response.json) | 1/1 |
| [Expunge option A](04%20History%20as%20versions%20(option%20A)/07-expunge-option-a.http): `POST /Observation/$expunge` | [200](04%20History%20as%20versions%20(option%20A)/07-expunge-option-a.response.json) | 1/1 |

## 05 History as instances (option B)

| Request | Status | Tests |
|---|---|---|
| [History of the cADL score](05%20History%20as%20instances%20(option%20B)/01-history-of-the-cadl-score.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](05%20History%20as%20instances%20(option%20B)/01-history-of-the-cadl-score.response.json) | 3/3 |
| [History of the cADL score (POST _search)](05%20History%20as%20instances%20(option%20B)/02-history-of-the-cadl-score-post-search.http): `POST /Observation/_search` | [200](05%20History%20as%20instances%20(option%20B)/02-history-of-the-cadl-score-post-search.response.json) | 3/3 |
| [Search the April results](05%20History%20as%20instances%20(option%20B)/03-search-the-april-results.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](05%20History%20as%20instances%20(option%20B)/03-search-the-april-results.response.json) | 3/3 |
| [cADL on 1 May](05%20History%20as%20instances%20(option%20B)/04-cadl-on-1-may.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](05%20History%20as%20instances%20(option%20B)/04-cadl-on-1-may.response.json) | 2/2 |
| [History with the evaluations](05%20History%20as%20instances%20(option%20B)/05-history-with-the-evaluations.http): `GET /Observation?subject-identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin\|85010112345&code=https://www.ehealth.fgov.be/standards/fhi` | [200](05%20History%20as%20instances%20(option%20B)/05-history-with-the-evaluations.response.json) | 3/3 |
| [Versions of one result](05%20History%20as%20instances%20(option%20B)/06-versions-of-one-result.http): `GET /Observation/292-cADL/_history` | [200](05%20History%20as%20instances%20(option%20B)/06-versions-of-one-result.response.json) | 2/2 |

## 06 Validation

| Request | Status | Tests |
|---|---|---|
| [Validate a result](06%20Validation/01-validate-a-result.http): `POST /Observation/$validate?profile=https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-scoreresult-belrai` | [200](06%20Validation/01-validate-a-result.response.json) | 2/2 |
| [Validate an evaluation](06%20Validation/02-validate-an-evaluation.http): `POST /Observation/$validate?profile=https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-belrai-assessment` | [200](06%20Validation/02-validate-an-evaluation.response.json) | 2/2 |
| [Validate the current API result](06%20Validation/03-validate-the-current-api-result.http): `POST /Observation/$validate?profile=https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-scoreresult-belrai` | [200](06%20Validation/03-validate-the-current-api-result.response.json) | 1/1 |
