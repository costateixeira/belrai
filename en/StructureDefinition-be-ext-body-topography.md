# BeExtBodyTopography - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## Extension: BeExtBodyTopography 

**Context of Use**

**Usage info**

**Usages:**

* Use this Extension: [BeScoreResult](StructureDefinition-be-scoreresult.md)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/hl7.fhir.be.belrai-sandbox|current/StructureDefinition/StructureDefinition-be-ext-body-topography.json)

### Formal Views of Extension Content

 [Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions). 

 

Other representations of profile: [CSV](../StructureDefinition-be-ext-body-topography.csv), [Excel](../StructureDefinition-be-ext-body-topography.xlsx), [Schematron](../StructureDefinition-be-ext-body-topography.sch) 



## Resource Content

```json
{
  "resourceType" : "StructureDefinition",
  "id" : "be-ext-body-topography",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm",
    "valueInteger" : 1
  }],
  "url" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-ext-body-topography",
  "version" : "0.1.0",
  "name" : "BeExtBodyTopography",
  "title" : "BeExtBodyTopography",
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
  "description" : "Describes the location or relative position on the body, such as superior/inferior, medial/lateral or internal/external.",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "fhirVersion" : "4.0.1",
  "mapping" : [{
    "identity" : "rim",
    "uri" : "http://hl7.org/v3",
    "name" : "RIM Mapping"
  }],
  "kind" : "complex-type",
  "abstract" : false,
  "context" : [{
    "type" : "element",
    "expression" : "Condition.bodySite"
  },
  {
    "type" : "element",
    "expression" : "Observation.bodySite"
  },
  {
    "type" : "element",
    "expression" : "DeviceUseStatement.bodySite"
  },
  {
    "type" : "element",
    "expression" : "Procedure.bodySite"
  }],
  "type" : "Extension",
  "baseDefinition" : "http://hl7.org/fhir/StructureDefinition/Extension",
  "derivation" : "constraint",
  "differential" : {
    "element" : [{
      "id" : "Extension",
      "path" : "Extension",
      "short" : "BeExtBodyTopography",
      "definition" : "Describes the location or relative position on the body, such as superior/inferior, medial/lateral or internal/external."
    },
    {
      "id" : "Extension.extension",
      "path" : "Extension.extension",
      "max" : "0"
    },
    {
      "id" : "Extension.url",
      "path" : "Extension.url",
      "fixedUri" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-ext-body-topography"
    },
    {
      "id" : "Extension.value[x]",
      "path" : "Extension.value[x]",
      "type" : [{
        "code" : "CodeableConcept"
      }],
      "binding" : {
        "strength" : "preferred",
        "valueSet" : "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-body-topography"
      }
    }]
  }
}

```
