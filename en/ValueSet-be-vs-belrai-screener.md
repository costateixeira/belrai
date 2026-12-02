# BelRAI Screener Value Set - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## ValueSet: BelRAI Screener Value Set 

 **References** 

This value set is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)

### Logical Definition (CLD)

 

### Expansion

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "be-vs-belrai-screener",
  "url" : "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-screener",
  "version" : "0.1.0",
  "name" : "BeVSBelraiScreener",
  "title" : "BelRAI Screener Value Set",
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
  "description" : "BelRAI Screener modules and the Palliative Screener, used as `Observation.code`.",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "filter" : [{
        "property" : "kind",
        "op" : "=",
        "value" : "screener"
      }]
    },
    {
      "system" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
      "concept" : [{
        "code" : "Palliative Screener"
      }]
    }]
  }
}

```
