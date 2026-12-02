# BelRAI Result Value Set - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## ValueSet: BelRAI Result Value Set 

 **References** 

* [BeScoreResultBelRAI](StructureDefinition-be-scoreresult-belrai.md)

### Logical Definition (CLD)

 

### Expansion

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "be-vs-belrai-result",
  "url" : "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-result",
  "version" : "0.1.0",
  "name" : "BeVSBelraiResult",
  "title" : "BelRAI Result Value Set",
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
  "description" : "Coded results of the BelRAI scales, CAPs and screeners, for example `cADL_2`.",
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
        "value" : "result"
      }]
    }]
  }
}

```
