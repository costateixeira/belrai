// Generated from common_translations_3.2.0.json and careset-codes.csv by generate_codesystems.py.
// Do not edit by hand - re-run the script to regenerate.

ValueSet: BeVSBelraiScreener
Id: be-vs-belrai-screener
Title: "BelRAI Screener Value Set"
Description: "BelRAI Screener modules and the Palliative Screener, used as `Observation.code`."
* ^url = "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/be-vs-belrai-screener"
* ^status = #active
* ^experimental = false
* include codes from system BeCSBelraiScore where kind = "screener"
* BeCSBelraiScore#"Palliative Screener"
