# BelRAI evaluation - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## Example Observation: BelRAI evaluation

Profile: [BeBelraiAssessment](StructureDefinition-be-belrai-assessment.md)

**BeExtRecorder**: Jan Janssens, Nurse - Sint-Maria Hospital

**BeExtRecordedDate**: 2026-04-02 10:15:00+0200

**identifier**: `https://api.ehealth.fgov.be/belrai/v1/evaluations`/155

**status**: Final

**category**: BelRAI

**code**: Home Care

**subject**: Marie Peeters (Identifier: [BeSSINNamingSystem](https://www.ehealth.fgov.be/standards/fhir/core/2.2.0/NamingSystem-be-ssin.html)/92030412345)

**effective**: 2026-04-01 09:00:00+0200 --> 2026-04-01 09:00:00+0200

**performer**: Jan Janssens, Nurse - Sint-Maria Hospital

**hasMember**: 

* [Observation Body Mass Index (sBMI)](Observation-belrai-sbmi.md)
* [Observation Activities of Daily Living](Observation-belrai-cadl.md)



## Resource Content

```json
{
  "resourceType" : "Observation",
  "id" : "belrai-assessment",
  "meta" : {
    "profile" : ["https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-belrai-assessment"]
  },
  "extension" : [{
    "url" : "https://www.ehealth.fgov.be/standards/fhir/core/StructureDefinition/be-ext-recorder",
    "valueReference" : {
      "display" : "Jan Janssens, Nurse - Sint-Maria Hospital"
    }
  },
  {
    "url" : "https://www.ehealth.fgov.be/standards/fhir/core/StructureDefinition/be-ext-recorded-date",
    "valueDateTime" : "2026-04-02T10:15:00+02:00"
  }],
  "identifier" : [{
    "system" : "https://api.ehealth.fgov.be/belrai/v1/evaluations",
    "value" : "155"
  }],
  "status" : "final",
  "category" : [{
    "coding" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "code" : "BelRAI"
    }]
  }],
  "code" : {
    "coding" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "code" : "HC"
    }]
  },
  "subject" : {
    "identifier" : {
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin",
      "value" : "92030412345"
    },
    "display" : "Marie Peeters"
  },
  "effectivePeriod" : {
    "start" : "2026-04-01T09:00:00+02:00",
    "end" : "2026-04-01T09:00:00+02:00"
  },
  "performer" : [{
    "display" : "Jan Janssens, Nurse - Sint-Maria Hospital"
  }],
  "hasMember" : [{
    "reference" : "Observation/belrai-sbmi"
  },
  {
    "reference" : "Observation/belrai-cadl"
  }]
}

```
