# core-clinical overlay (temporary)

Copies of core-clinical artifacts that BeScoreResultBelrai depends on, in the state the BelRAI profile needs:

- `BeScoreResult.fsh`: from PR #177 (branch `scoreresult-busdoc`), where `category` is bound preferred instead of required.
- `BeVSScore.fsh`: from `master`, plus one line at the end: `* include codes from valueset BeVSBelraiScore`.
- the rest, unchanged from `master`: what BeScoreResult needs to build (score category, body site, laterality, topography, aliases).

Remove this folder once core-clinical publishes both changes, and add `hl7.fhir.be.core-clinical` as a dependency in `sushi-config.yaml` instead.
