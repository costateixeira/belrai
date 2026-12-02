# BeModelScoreResultBelrai to be-scoreresult-belrai mapping - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## ConceptMap: BeModelScoreResultBelrai to be-scoreresult-belrai mapping 



## Resource Content

```json
{
  "resourceType" : "ConceptMap",
  "id" : "map-be-scoreresult-belrai",
  "url" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/ConceptMap/map-be-scoreresult-belrai",
  "version" : "0.1.0",
  "name" : "MapBeScoreresultBelrai",
  "title" : "BeModelScoreResultBelrai to be-scoreresult-belrai mapping",
  "status" : "draft",
  "experimental" : false,
  "date" : "2026-12-02T09:43:50+00:00",
  "publisher" : "HL7 Belgium",
  "contact" : [{
    "name" : "HL7 Belgium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://www.hl7belgium.org"
    }]
  }],
  "description" : "Mapping from the BeModelScoreResultBelrai logical model to the be-scoreresult-belrai profile",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "group" : [{
    "source" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/BeModelScoreResultBelrai",
    "target" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-scoreresult-belrai",
    "element" : [{
      "code" : "identifier",
      "display" : "Identifier",
      "target" : [{
        "code" : "identifier",
        "display" : "identifier",
        "equivalence" : "equivalent",
        "comment" : "1..* as in the CareSet. The API's contained scores carry no identifier."
      }]
    },
    {
      "code" : "patient",
      "display" : "Patient",
      "target" : [{
        "code" : "subject",
        "display" : "subject",
        "equivalence" : "equivalent"
      }]
    },
    {
      "code" : "evaluator",
      "display" : "Evaluator",
      "target" : [{
        "code" : "performer",
        "display" : "performer",
        "equivalence" : "equivalent",
        "comment" : "0..*. Business rule: the recorder is the same person as the performer."
      }]
    },
    {
      "code" : "recorder",
      "display" : "Recorder",
      "target" : [{
        "code" : "extension:recorder",
        "display" : "recorder",
        "equivalence" : "equivalent",
        "comment" : "BeExtRecorder 1..1 in the draft (chosen 25/11/2026, for WG review). OPEN: the CareSet allows the software itself, BeExtRecorder does not. The API sends no recorder."
      }]
    },
    {
      "code" : "recordedDate",
      "display" : "Recorded Date",
      "target" : [{
        "code" : "extension:recordedDate",
        "display" : "recordedDate",
        "equivalence" : "equivalent",
        "comment" : "BeExtRecordedDate 1..1 in the draft (chosen 25/11/2026, for WG review). The API sends the upload date in issued."
      }]
    },
    {
      "code" : "observationDate",
      "display" : "Observation Date",
      "target" : [{
        "code" : "effective[x]",
        "display" : "effective[x]",
        "equivalence" : "equivalent",
        "comment" : "effectivePeriod with start = end, because the profile derives from BeScoreResult, which requires a period (chosen 01/12/2026, TODO); an open start breaks date search. The CareSet and the API use a dateTime."
      }]
    },
    {
      "code" : "instrumentType",
      "display" : "Instrumenttype",
      "target" : [{
        "equivalence" : "unmatched",
        "comment" : "OPEN: category in the CareSet; code and method of the parent in the API, and not on the score."
      }]
    },
    {
      "code" : "hasMember",
      "display" : "hasMember",
      "target" : [{
        "code" : "hasMember",
        "display" : "hasMember",
        "equivalence" : "equivalent",
        "comment" : "OPEN: the CareSet groups regular evaluations with a FHIR document, the API with a parent Observation (BeBelraiAssessment)."
      }]
    },
    {
      "code" : "belraiCategory",
      "display" : "BelRAI Category",
      "target" : [{
        "code" : "category:belrai",
        "display" : "category",
        "equivalence" : "equivalent",
        "comment" : "Fixed BelRAI. The API sends survey, without a system."
      }]
    },
    {
      "code" : "code",
      "display" : "Code van de Zorgschaal, CAP, BelRAI Screener of evaluatieschaal",
      "target" : [{
        "code" : "code",
        "display" : "code",
        "equivalence" : "equivalent",
        "comment" : "Required binding to BeVSBelraiScore, because BeScoreResult binds code required. OPEN: the code of the screener total is a placeholder in the CareSet."
      }]
    },
    {
      "code" : "minMax",
      "display" : "Min-Max",
      "target" : [{
        "code" : "referenceRange",
        "display" : "referenceRange",
        "equivalence" : "equivalent",
        "comment" : "0..1. The API does not send it."
      }]
    },
    {
      "code" : "value[x]",
      "display" : "Value/Score",
      "target" : [{
        "code" : "value[x]",
        "display" : "value[x]",
        "equivalence" : "equivalent",
        "comment" : "The CareSet says Observation.ValueCode, which does not exist. Number for a CAP, with the coded result in interpretation (chosen 25/11/2026, for WG review). All data types stay open."
      }]
    },
    {
      "code" : "status",
      "display" : "Status",
      "target" : [{
        "code" : "status",
        "display" : "status",
        "equivalence" : "equivalent",
        "comment" : "ASSUMED: required binding to final and entered-in-error."
      }]
    },
    {
      "code" : "domain",
      "display" : "Domein",
      "target" : [{
        "code" : "category:capDomain",
        "display" : "category",
        "equivalence" : "equivalent",
        "comment" : "ASSUMED: required binding on the slice. OPEN: neither source says which domain a CAP belongs to."
      }]
    },
    {
      "code" : "method",
      "display" : "Method",
      "target" : [{
        "code" : "method",
        "display" : "method",
        "equivalence" : "equivalent",
        "comment" : "Not bound: the CareSet gives no content for VS_ClinicalAssessmentScales_method. The API puts the instrument here."
      }]
    },
    {
      "code" : "codeDisplay",
      "display" : "Observation.Code.Display",
      "target" : [{
        "equivalence" : "unmatched",
        "comment" : "display is 0..1 and describes the code. The description of a value goes in interpretation. A change of the CareSet is needed."
      }]
    },
    {
      "code" : "interpretation",
      "display" : "Observation.Interpretation",
      "target" : [{
        "code" : "interpretation",
        "display" : "interpretation",
        "equivalence" : "equivalent",
        "comment" : "ASSUMED: extensible binding to BeVSBelraiResult, replacing the base value set."
      }]
    },
    {
      "code" : "note",
      "display" : "Note",
      "target" : [{
        "code" : "note",
        "display" : "note",
        "equivalence" : "equivalent"
      }]
    }]
  }]
}

```
