# BeScoreResultBelRAI model - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## Logical Model: BeScoreResultBelRAI model 

**Usages:**

* This Logical Model is not used by any profiles in this Specification

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.fhir.be.belrai-sandbox|current/StructureDefinition/StructureDefinition-BeModelScoreResultBelrai.json)

### Formal Views of Profile Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-BeModelScoreResultBelrai.csv), [Excel](../StructureDefinition-BeModelScoreResultBelrai.xlsx) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "BeModelScoreResultBelrai",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/structuredefinition-type-characteristics",
    "valueCode" : "can-be-target"
  }],
  "url" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/BeModelScoreResultBelrai",
  "version" : "0.1.0",
  "name" : "BeModelScoreResultBelrai",
  "title" : "BeScoreResultBelRAI model",
  "status" : "draft",
  "date" : "2026-12-02T09:43:50+00:00",
  "publisher" : "HL7 Belgium",
  "contact" : [{
    "name" : "HL7 Belgium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://www.hl7belgium.org"
    }]
  }],
  "description" : "Logical model for the BeScoreResultBelRAI CareSet - the results of a BelRAI evaluation (scores on scales, CAPs and screeners) of a patient.",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "fhirVersion" : "4.0.1",
  "kind" : "logical",
  "abstract" : false,
  "type" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/BeModelScoreResultBelrai",
  "baseDefinition" : "http://hl7.org/fhir/StructureDefinition/Base",
  "derivation" : "specialization",
  "differential" : {
    "element" : [{
      "id" : "BeModelScoreResultBelrai",
      "path" : "BeModelScoreResultBelrai",
      "short" : "BeScoreResultBelRAI model",
      "definition" : "Logical model for the BeScoreResultBelRAI CareSet - the results of a BelRAI evaluation (scores on scales, CAPs and screeners) of a patient."
    },
    {
      "id" : "BeModelScoreResultBelrai.identifier",
      "path" : "BeModelScoreResultBelrai.identifier",
      "short" : "Identifier of the BelRAI evaluation",
      "definition" : "Identifier of the BelRAI evaluation",
      "min" : 1,
      "max" : "*",
      "type" : [{
        "code" : "Identifier"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.patient",
      "path" : "BeModelScoreResultBelrai.patient",
      "short" : "The patient the BelRAI evaluation is taken for",
      "definition" : "The patient the BelRAI evaluation is taken for",
      "min" : 1,
      "max" : "1",
      "type" : [{
        "code" : "Reference"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.evaluator",
      "path" : "BeModelScoreResultBelrai.evaluator",
      "short" : "Care professional or organization responsible for taking the BelRAI evaluation",
      "definition" : "Care professional or organization responsible for taking the BelRAI evaluation",
      "min" : 0,
      "max" : "*",
      "type" : [{
        "code" : "Reference"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.recorder",
      "path" : "BeModelScoreResultBelrai.recorder",
      "short" : "The person or system that records the evaluation in the record - the same care provider, another collaborator, or the software itself when recording is automatic",
      "definition" : "The person or system that records the evaluation in the record - the same care provider, another collaborator, or the software itself when recording is automatic",
      "min" : 1,
      "max" : "1",
      "type" : [{
        "code" : "Reference"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.recordedDate",
      "path" : "BeModelScoreResultBelrai.recordedDate",
      "short" : "Date the BelRAI evaluation was finally entered in the system",
      "definition" : "Date the BelRAI evaluation was finally entered in the system",
      "min" : 1,
      "max" : "1",
      "type" : [{
        "code" : "dateTime"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.observationDate",
      "path" : "BeModelScoreResultBelrai.observationDate",
      "short" : "End date of the observation and/or reference period for all information collected during the evaluation",
      "definition" : "End date of the observation and/or reference period for all information collected during the evaluation",
      "min" : 1,
      "max" : "1",
      "type" : [{
        "code" : "dateTime"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.instrumentType",
      "path" : "BeModelScoreResultBelrai.instrumentType",
      "short" : "Standardised assessment form for a care sector or target group, for example Home Care or Palliative Care",
      "definition" : "Value set in the CareSet: VS_BelRAI_Instrument_Category",
      "min" : 0,
      "max" : "1",
      "type" : [{
        "code" : "CodeableConcept"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.hasMember",
      "path" : "BeModelScoreResultBelrai.hasMember",
      "short" : "Groups the separate observations",
      "definition" : "Groups the separate observations",
      "min" : 0,
      "max" : "*",
      "type" : [{
        "code" : "Reference"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.belraiCategory",
      "path" : "BeModelScoreResultBelrai.belraiCategory",
      "short" : "The category of the medical evaluation, always BelRAI",
      "definition" : "Value set in the CareSet: VS_BelRAI_Category",
      "min" : 0,
      "max" : "1",
      "type" : [{
        "code" : "CodeableConcept"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.code",
      "path" : "BeModelScoreResultBelrai.code",
      "short" : "Identifies the scale, the CAP or the BelRAI Screener module",
      "definition" : "Value sets in the CareSet: VS_BelRAI_Scale_Code, VS_BelRAI_CAP_Code, VS_BelRAI_Screener_Scores_Code (also written VS_BelRAI_Screener_Code)",
      "min" : 1,
      "max" : "1",
      "type" : [{
        "code" : "CodeableConcept"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.minMax",
      "path" : "BeModelScoreResultBelrai.minMax",
      "short" : "The possible score range of the scale, for example 0-12",
      "definition" : "The possible score range of the scale, for example 0-12",
      "min" : 0,
      "max" : "1",
      "type" : [{
        "code" : "Range"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.value[x]",
      "path" : "BeModelScoreResultBelrai.value[x]",
      "short" : "The (calculated) score of the scale, or the result of the CAP or screener module",
      "definition" : "The (calculated) score of the scale, or the result of the CAP or screener module",
      "min" : 0,
      "max" : "1",
      "type" : [{
        "code" : "Quantity"
      },
      {
        "code" : "CodeableConcept"
      },
      {
        "code" : "string"
      },
      {
        "code" : "boolean"
      },
      {
        "code" : "integer"
      },
      {
        "code" : "Range"
      },
      {
        "code" : "Ratio"
      },
      {
        "code" : "SampledData"
      },
      {
        "code" : "time"
      },
      {
        "code" : "dateTime"
      },
      {
        "code" : "Period"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.status",
      "path" : "BeModelScoreResultBelrai.status",
      "short" : "Status of the observation, final by default",
      "definition" : "Value set in the CareSet: VS_Status - final | entered-in-error",
      "min" : 1,
      "max" : "1",
      "type" : [{
        "code" : "code"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.domain",
      "path" : "BeModelScoreResultBelrai.domain",
      "short" : "The CAP domain the observation belongs to, for example Functional Performance",
      "definition" : "Value set in the CareSet: VS_BelRAI_CAP_Domain_Category",
      "min" : 0,
      "max" : "*",
      "type" : [{
        "code" : "CodeableConcept"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.method",
      "path" : "BeModelScoreResultBelrai.method",
      "short" : "How the observation was obtained",
      "definition" : "Value set in the CareSet: VS_ClinicalAssessmentScales_method",
      "min" : 0,
      "max" : "1",
      "type" : [{
        "code" : "CodeableConcept"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.codeDisplay",
      "path" : "BeModelScoreResultBelrai.codeDisplay",
      "short" : "The description that goes with the value of the score, and the description of the screener modules",
      "definition" : "The description that goes with the value of the score, and the description of the screener modules",
      "min" : 0,
      "max" : "*",
      "type" : [{
        "code" : "string"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.interpretation",
      "path" : "BeModelScoreResultBelrai.interpretation",
      "short" : "The conclusion drawn from the total score",
      "definition" : "The conclusion drawn from the total score",
      "min" : 0,
      "max" : "*",
      "type" : [{
        "code" : "CodeableConcept"
      }]
    },
    {
      "id" : "BeModelScoreResultBelrai.note",
      "path" : "BeModelScoreResultBelrai.note",
      "short" : "Free text field",
      "definition" : "Free text field",
      "min" : 0,
      "max" : "*",
      "type" : [{
        "code" : "Annotation"
      }]
    }]
  }
}

```
