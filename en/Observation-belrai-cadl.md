# BelRAI CAP: activities of daily living - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## Example Observation: BelRAI CAP: activities of daily living

Profile: [BeScoreResultBelRAI](StructureDefinition-be-scoreresult-belrai.md)

**BeExtRecordedDate**: 2026-04-02 10:15:00+0200

**BeExtRecorder**: Jan Janssens, Nurse - Sint-Maria Hospital

**identifier**: `https://api.ehealth.fgov.be/belrai/v1/evaluations`/155

**status**: Final

**category**: BelRAI, Functional Performance

**code**: Activities of Daily Living

**subject**: Marie Peeters (Identifier: [BeSSINNamingSystem](https://www.ehealth.fgov.be/standards/fhir/core/2.2.0/NamingSystem-be-ssin.html)/92030412345)

**effective**: 2026-04-01 09:00:00+0200 --> 2026-04-01 09:00:00+0200

**performer**: Jan Janssens, Nurse - Sint-Maria Hospital

**value**: 2

**interpretation**: Geactiveerd op de mogelijkheid tot verbetering.



## Resource Content

```json
{
  "resourceType" : "Observation",
  "id" : "belrai-cadl",
  "meta" : {
    "profile" : ["https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-scoreresult-belrai"]
  },
  "extension" : [{
    "url" : "https://www.ehealth.fgov.be/standards/fhir/core/StructureDefinition/be-ext-recorded-date",
    "valueDateTime" : "2026-04-02T10:15:00+02:00"
  },
  {
    "url" : "https://www.ehealth.fgov.be/standards/fhir/core/StructureDefinition/be-ext-recorder",
    "valueReference" : {
      "display" : "Jan Janssens, Nurse - Sint-Maria Hospital"
    }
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
  },
  {
    "coding" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "code" : "FunctionalPerformance"
    }]
  }],
  "code" : {
    "coding" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "code" : "cADL"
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
  "valueInteger" : 2,
  "interpretation" : [{
    "coding" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "code" : "cADL_2"
    }]
  }]
}

```
