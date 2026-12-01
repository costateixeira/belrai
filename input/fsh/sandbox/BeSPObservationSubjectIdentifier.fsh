// Sandbox only, not for core-clinical. Status active: HAPI ignores search parameters in draft.
// The FHIR way to find a patient's observations by SSIN, without Patient resources on the server, is the
// :identifier modifier: subject:identifier=<ssin system>|<ssin>. HAPI FHIR does not support it, so the
// sandbox adds this search parameter: subject-identifier=<ssin system>|<ssin>.
Instance: be-sp-observation-subject-identifier
InstanceOf: SearchParameter
Usage: #definition
Title: "Observation subject identifier (sandbox)"
* url = "https://www.ehealth.fgov.be/standards/fhir/core-clinical/SearchParameter/be-sp-observation-subject-identifier"
* name = "BeSPObservationSubjectIdentifier"
* status = #active
* experimental = true
* description = "Sandbox only: searches the identifier in Observation.subject (the SSIN). Standard FHIR uses subject:identifier, which HAPI FHIR does not support."
* code = #subject-identifier
* base = #Observation
* type = #token
* expression = "Observation.subject.identifier"
