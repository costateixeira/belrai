---
name: belrai-package
description: Build your own FHIR specification package from the BelRAI sandbox - profiles, terminology, examples and captured request/response pairs for each FHIR interaction - and use it in the HL7 validator, a HAPI server or an implementation guide. Use when someone wants a package (.tgz), to ship their own variant of the specification, to document API requests and responses, or to publish examples with an IG.
---

# Building a BelRAI specification package

A FHIR package is a `.tgz` with a `package/` folder: `package.json`, an `.index.json`, the conformance resources, and `example/`. The validator, HAPI and the IG Publisher all read it.

## Make your own variant

1. Give it a name and version in `sushi-config.yaml`: `id` (e.g. `org.example.belrai-myproject`), `version`, `title`. Keep `canonical` unless you also rename every URL: the profiles reference each other by canonical URL.
2. Change profiles or terminology (`belrai-profile-changes`), add examples (`belrai-examples`).
3. Build:
   ```bash
   sushi .
   node tools/capture.mjs        # optional: request/response pairs, needs the server (belrai-sandbox-server)
   node tools/pack.mjs           # output/<id>-<version>.tgz
   ```

Contents of the package:

| Path in the .tgz | From |
|---|---|
| `package/package.json` | `sushi-config.yaml`: id, version, canonical, dependencies (`hl7.fhir.be.core` 2.2.0) |
| `package/<Type>-<id>.json` | profiles, extensions, code systems, value sets, concept map, search parameter |
| `package/example/` | SUSHI examples + `api-proposed/*.json` (the proposed API responses) |
| `package/other/api-examples/` | `api-examples/`: each request as `.http`, each response as `.response.json`, and `README.md` |

## Request and response examples

The requests are defined once, in the Bruno collection (`belrai-workflows`). `node tools/capture.mjs` runs them against the server and records exactly what was sent and received:

```
api-examples/03 Evolution of a score/01-cadl-over-time.http             GET .../Observation?subject-identifier=...&code=...|cADL&_sort=-date
api-examples/03 Evolution of a score/01-cadl-over-time.response.json    the searchset Bundle
api-examples/README.md                                                  index: request, status, tests passed
```

Options: `--folder "02 Retrieval"` for one folder, `--env <name>` for another server, `--report run.json` to convert a report from `bru run --output`.

To document an interaction in a specification: take the `.http` as the request, the `.response.json` as the response. In an IG, responses that are FHIR resources can also go in `input/examples/` (IG Publisher) or be listed in `sushi-config.yaml` `resources:`; the `.http` text belongs in a page (`input/pagecontent/*.md`) as a code block.

Note: the sandbox uses `subject-identifier` (HAPI limitation). In a specification for other servers, write the standard `subject:identifier`.

## Use the package

- **HL7 validator**: `java -jar validator_cli.jar my.json -version 4.0.1 -ig output/<id>-<version>.tgz -tx n/a` (be-core is fetched automatically as a dependency).
- **HAPI at startup**: add to `docker/hapi/belrai.yaml`, mount `output/` in the compose file (`- ../output:/packages:ro`), then `down -v` and `up -d`:
  ```yaml
  hapi:
    fhir:
      # HAPI skips draft resources when installing a package; the BelRAI profiles are drafts.
      validate_resource_status_for_package_upload: false
      implementationguides:
        belrai:
          name: hl7.fhir.be.belrai-sandbox
          version: 0.1.0
          packageUrl: file:///packages/hl7.fhir.be.belrai-sandbox-0.1.0.tgz
          installMode: STORE_AND_INSTALL
  ```
  Tested with HAPI 8.12: the profiles, code systems, value sets, ConceptMap and search parameter are installed; the examples are not (use `node tools/upload.mjs --only examples`). `upload.mjs` does it all without a restart.
- **Another IG**: copy the `.tgz` into the FHIR package cache as `~/.fhir/packages/<id>#<version>/` (unpacked), then add `<id>: <version>` under `dependencies` in that IG's `sushi-config.yaml`.
- **Full IG with pages**: this repository is FSH-only. For a rendered guide, the artifacts go to core-clinical, which builds with the IG Publisher (`_genonce`). There, add the request/response examples as pages.
