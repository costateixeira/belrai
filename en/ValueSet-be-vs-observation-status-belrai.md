# BelRAI Observation Status Value Set - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## ValueSet: BelRAI Observation Status Value Set 

 **References** 

* [BeBelraiAssessment](StructureDefinition-be-belrai-assessment.md)
* [BeScoreResultBelRAI](StructureDefinition-be-scoreresult-belrai.md)

### Logical Definition (CLD)

 

### Expansion

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "be-vs-observation-status-belrai",
  "url" : "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-observation-status-belrai",
  "version" : "0.1.0",
  "name" : "BeVSObservationStatusBelrai",
  "title" : "BelRAI Observation Status Value Set",
  "status" : "active",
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
  "description" : "Only final BelRAI evaluations are exchanged; entered-in-error is a fallback.",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://hl7.org/fhir/observation-status",
      "concept" : [{
        "code" : "final"
      },
      {
        "code" : "entered-in-error"
      }]
    }]
  }
}

```
