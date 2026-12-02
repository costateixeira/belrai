# BelRAI Instrument Value Set - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## ValueSet: BelRAI Instrument Value Set 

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
  "id" : "be-vs-belrai-instrument",
  "url" : "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-instrument",
  "version" : "0.1.0",
  "name" : "BeVSBelraiInstrument",
  "title" : "BelRAI Instrument Value Set",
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
  "description" : "BelRAI instruments, for example Home Care.",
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
        "value" : "instrument"
      }]
    }]
  }
}

```
