# Observation subject identifier (sandbox) - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## SearchParameter: Observation subject identifier (sandbox) (Experimental) 



## Resource Content

```json
{
  "resourceType" : "SearchParameter",
  "id" : "be-sp-observation-subject-identifier",
  "url" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/SearchParameter/be-sp-observation-subject-identifier",
  "version" : "0.1.0",
  "name" : "BeSPObservationSubjectIdentifier",
  "status" : "active",
  "experimental" : true,
  "date" : "2026-12-02T09:43:50+00:00",
  "publisher" : "HL7 Belgium",
  "contact" : [{
    "name" : "HL7 Belgium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://www.hl7belgium.org"
    }]
  }],
  "description" : "Sandbox only: searches the identifier in Observation.subject (the SSIN). Standard FHIR uses subject:identifier, which HAPI FHIR does not support.",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "code" : "subject-identifier",
  "base" : ["Observation"],
  "type" : "token",
  "expression" : "Observation.subject.identifier"
}

```
