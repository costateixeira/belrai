// Generated from common_translations_3.2.0.json and careset-codes.csv by generate_codesystems.py.
// Do not edit by hand - re-run the script to regenerate.

ValueSet: BeVSBelraiScore
Id: be-vs-belrai-score
Title: "BelRAI Score Value Set"
Description: "All BelRAI scales, CAPs and screener modules, used as `Observation.code`."
* ^url = "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-score"
* ^status = #active
* ^experimental = false
* include codes from system BeCSBelraiScore where kind = "scale"
* include codes from system BeCSBelraiScore where kind = "cap"
* include codes from system BeCSBelraiScore where kind = "screener"
* BeCSBelraiScore#"Palliative Screener"
