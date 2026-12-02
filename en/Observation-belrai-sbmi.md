# BelRAI scale: Body Mass Index - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## Example Observation: BelRAI scale: Body Mass Index

Profile: [BeScoreResultBelRAI](StructureDefinition-be-scoreresult-belrai.md)

**BeExtRecordedDate**: 2026-04-02 10:15:00+0200

**BeExtRecorder**: Jan Janssens, Nurse - Sint-Maria Hospital

**identifier**: `https://api.ehealth.fgov.be/belrai/v1/evaluations`/155

**status**: Final

**category**: BelRAI

**code**: Body Mass Index (sBMI)

**subject**: Marie Peeters (Identifier: [BeSSINNamingSystem](https://www.ehealth.fgov.be/standards/fhir/core/2.2.0/NamingSystem-be-ssin.html)/92030412345)

**effective**: 2026-04-01 09:00:00+0200 --> 2026-04-01 09:00:00+0200

**performer**: Jan Janssens, Nurse - Sint-Maria Hospital

**value**: 28.5 kg/m2 (Details: UCUM codekg/m2 = 'kg/m2')

**interpretation**: 27-30



## Resource Content

```json
{
  "resourceType" : "Observation",
  "id" : "belrai-sbmi",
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
  }],
  "code" : {
    "coding" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "code" : "sBMI"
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
  "valueQuantity" : {
    "value" : 28.5,
    "system" : "http://unitsofmeasure.org",
    "code" : "kg/m2"
  },
  "interpretation" : [{
    "coding" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "code" : "sBMI_interval_27_30"
    }]
  }]
}

```
