# Score Category - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## CodeSystem: Score Category 

This Code system is referenced in the definition of the following value sets:

* [Score Category ValueSet](ValueSet-be-vs-scorecategory.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "be-cs-score-category",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm",
    "valueInteger" : 1
  }],
  "url" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-score-category",
  "version" : "0.1.0",
  "name" : "BeCSScoreCategory",
  "title" : "Score Category",
  "status" : "active",
  "experimental" : false,
  "date" : "2021-01-10T10:59:49+00:00",
  "publisher" : "HL7 Belgium",
  "contact" : [{
    "name" : "HL7 Belgium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://www.hl7belgium.org"
    }]
  }],
  "description" : "Score Category",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "caseSensitive" : false,
  "content" : "complete",
  "count" : 3,
  "concept" : [{
    "code" : "risk",
    "display" : "Risk score",
    "definition" : "Risk score",
    "designation" : [{
      "language" : "fr-BE",
      "value" : "Risk score"
    },
    {
      "language" : "nl-BE",
      "value" : "Risk score"
    }]
  },
  {
    "code" : "pain",
    "display" : "Pain score",
    "definition" : "Pain score",
    "designation" : [{
      "language" : "fr-BE",
      "value" : "Pain Score"
    },
    {
      "language" : "nl-BE",
      "value" : "Pain Score"
    }]
  },
  {
    "code" : "other",
    "display" : "Other",
    "definition" : "Other",
    "designation" : [{
      "language" : "fr-BE",
      "value" : "Autre"
    },
    {
      "language" : "nl-BE",
      "value" : "andere"
    }]
  }]
}

```
