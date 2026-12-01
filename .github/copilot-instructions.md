# Instructions for coding assistants

This repository drafts the HL7 Belgium FHIR R4 specification for BelRAI evaluations and results (artifacts for core-clinical), with a HAPI sandbox, a Bruno collection and tools.

Before working on it, read the skill that matches the task in `.github/skills/`:

| Task | Skill |
|---|---|
| any question about the BelRAI model, codes, files or decisions | `belrai-spec` |
| start, load, reset or troubleshoot the FHIR server | `belrai-sandbox-server` |
| write example instances, install or run SUSHI, validate | `belrai-examples` |
| run, demo or extend the Bruno requests and tests | `belrai-workflows` |
| change a profile, value set, code or label | `belrai-profile-changes` |
| build a package, capture request/response examples | `belrai-package` |

Rules that always apply:

- Never edit generated files by hand: `input/fsh/codesystems/BeCSBelraiScore.fsh`, `input/fsh/valuesets/BeVSBelrai*.fsh`, `input/fsh/maps/`, `api-proposed/`, `bruno/**/*.bru`, `api-examples/`. Change their generator and rerun it.
- Do not change the files received from others: `GET_*.json`, `POST_*.json`, `CARE-01+BelRAI+FHIR+API.doc`, `common_translations_*.json`.
- Open design questions (date type, history as versions or instances, recorder, instrument on results, CAP domain, English labels) are working-group decisions. Point them out; do not settle them in code.
- After a change: `sushi .` must report 0 errors, and the Bruno collection must pass (`cd bruno && npx -y @usebruno/cli@2 run --env local`).
- Element names in FHIR are case-sensitive types and paths (`effectivePeriod`, `Period`, `valueQuantity`).
