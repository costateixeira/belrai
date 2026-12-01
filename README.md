# BelRAI FHIR workbench

Draft FHIR R4 profiles, terminology, examples and test tools for exchanging **BelRAI evaluations and their results** (scales, CAPs, screener modules) in Belgium. The artifacts are meant for HL7 Belgium [core-clinical](https://github.com/hl7-be/core-clinical); this repository is where they are drafted and tried out, together with the CARE-01 BelRAI FHIR API.

Status: draft, for discussion in the HL7 Belgium working group. Open questions are listed in [`notes/belrai-api-design-note.md`](notes/belrai-api-design-note.md).

## Quick start

Needs Docker, Node.js 18+ and SUSHI (`npm install -g fsh-sushi`).

```bash
docker compose -f docker/docker-compose.yml up -d    # HAPI FHIR R4 on http://localhost:8080/fhir (web UI on :8080)
sushi .                                               # FSH -> fsh-generated/resources
node tools/upload.mjs --wait 300                      # profiles, terminology, examples, API samples
cd bruno && npx -y @usebruno/cli@2 run --env local    # 39 requests, 84 tests
```

## What is here

| | |
|---|---|
| `input/fsh/` | profiles `BeScoreResultBelrai`, `BeBelraiAssessment`; code system `BeCSBelraiScore` and value sets (generated); logical model; examples; ConceptMap (generated) |
| `input/fsh/core-clinical-overlay/` | temporary copies of core-clinical artifacts the profiles depend on |
| `generate_codesystems.py`, `extract_careset.py` | terminology generator from the BelRAI platform dictionary and the CareSet |
| `mappings/` | CareSet-to-profile mapping (source of the ConceptMap) |
| `api-proposed/` | CARE-01 API responses as they would be with the proposed changes |
| `notes/` | design note; review of the API specification |
| `docker/` | HAPI FHIR sandbox server |
| `bruno/` | Bruno collection: retrieval, evolution of a score, history options, validation |
| `api-examples/` | captured requests and responses |
| `tools/` | upload, package, capture, ConceptMap, sample and collection generators |
| `.github/skills/` | how-to guides for people and coding assistants (GitHub Copilot, Claude) |

## Guides

- [How the specification is set up](.github/skills/belrai-spec/SKILL.md)
- [Run the sandbox server](.github/skills/belrai-sandbox-server/SKILL.md)
- [Create examples with SUSHI](.github/skills/belrai-examples/SKILL.md)
- [Test workflows with Bruno](.github/skills/belrai-workflows/SKILL.md)
- [Change profiles or terminology](.github/skills/belrai-profile-changes/SKILL.md)
- [Build your own package with request/response examples](.github/skills/belrai-package/SKILL.md)
