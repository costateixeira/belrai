// Generated from common_translations_3.2.0.json and careset-codes.csv by generate_codesystems.py.
// Do not edit by hand - re-run the script to regenerate.

ValueSet: BeVSBelraiResult
Id: be-vs-belrai-result
Title: "BelRAI Result Value Set"
Description: "Coded results of the BelRAI scales, CAPs and screeners, for example `cADL_2`."
* ^url = "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-result"
* ^status = #active
* ^experimental = false
* include codes from system BeCSBelraiScore where kind = "result"
