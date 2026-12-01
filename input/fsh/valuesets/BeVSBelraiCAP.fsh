// Generated from common_translations_3.2.0.json and careset-codes.csv by generate_codesystems.py.
// Do not edit by hand - re-run the script to regenerate.

ValueSet: BeVSBelraiCAP
Id: be-vs-belrai-cap
Title: "BelRAI CAP Value Set"
Description: "BelRAI Collaborative Action Plans (CAPs), used as `Observation.code`."
* ^url = "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-cap"
* ^status = #active
* ^experimental = false
* include codes from system BeCSBelraiScore where kind = "cap"
