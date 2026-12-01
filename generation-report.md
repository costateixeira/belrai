# Generation report

512 codes from 524 dictionary keys (`my_*` left out) and 140 CareSet rows.

| Kind | Codes |
|---|---|
| scale | 44 |
| cap | 70 |
| screener | 8 |
| result | 367 |
| instrument | 14 |
| cap-domain | 8 |
| category | 1 |

`Palliative Screener` is an instrument; the screener and score value sets also include it, as it is a code of its own.

## To decide

- `aMAPLe` (CareSet) is `aMAPLE` on the platform; the platform code is used.
- `sAGE`: the CareSet gives no usable range (????).
- `sBMI`: the CareSet gives no usable range (???).
- `sFRAILTY`: the CareSet gives no usable range (empty).
- Struck-through English label in the CareSet, code and label kept for now: `cMHEXER`, `cMHSMOKE`, `cMHSUBUSE`, `cMHWTMGT`, `cDENTISTREFER`.
- `BelRAI Screener total Code` in the CareSet is a placeholder: not emitted. `scr_fulleval` and `scr_no_fulleval` have no `score` until it exists.
- `LTFC` is kept as the CareSet's table writes it; its text says LTCF.
- Neither source says which domain a CAP belongs to.
- Range results of `sBMI` share their bounds (18.5-25, 25-27): the source does not say which side is inclusive.

## On the platform, not in the CareSet

- `rHSFALLS` (scale): Falls Risk in Hospital (rHSFALLS)
- `sSRMOOD` (scale): Self-reported Mood Scale
- `ctHSDELIRIUM` (cap): Delirium - Behandeling
- `bisEPA` (screener): Risico op een ernstige psychiatrische aandoening
- `bisPallzorg` (screener): Aanwijzingen voor palliatieve zorgnoden’
- `bisPict1` (screener): PICT-1 of BelRAI Palliative Screener

## Scores without coded results

`sADLLF`, `sADLSF`, `sAGE`, `sDIVERT`, `sDSI`, `sFUNH`, `sHSADLSF`, `sHSDRSSF`, `sMANIA`, `sPSSL`, `sPSSS`, `sRHO`, `sRISE`, `sSCI`, `sSOCWD`, `sSOS`

## Label differences (platform label used)

| Code | Language | Platform | CareSet |
|---|---|---|---|
| sBMI | fr | Body Mass Index (sBMI) | Body Body Mass Index (sBMI)Index |
| cENVIR | fr | Optimalisation de l'environnement à domicile | Optimisation de l'environnement à domicile |
| cHSINSTITUTION | nl | Kans op opname in een voorziening - Ziekenhuis | Kans op opname in een voorziening |
| cHSINSTITUTION | fr | Risque d'institutionnalisation - Hôpital | Risque d'institutionnalisation |
| cHSINSTITUTION | de | Risiko der Unterbringung in einer Langzeitpflegestruktur - Krankenhauss | Risiko der Unterbringung in einer Langzeitpflegestruktur |
| cMHCTRLINT | fr | Interventions axées sur le contrôle | Interventions axées sur le controle |
| cMHPAIN | fr | Douleur - Santé mentale | Douleur - Soin palliatif |
| cPCMOOD | nl | Stemming-Palliative Care | Stemmingsstoornissen – Stemming-Palliative Care |
| cPCPAIN | fr | Douleur - Soin palliatif | Douleur - Palliative Care |
| cRISK | fr | Risque d'institutionnalisation | Risque d'institutionalisation |
| cpHSPULCER | fr | Ulcères de pression - Hôpital | Ulcères de pression |

## Dictionary keys left out

- `caps`: user interface label
- `main`: user interface label
- `scales`: user interface label
- `screeners`: user interface label
- `scr_main`: user interface label
- `scr_fulleval_tooltip`: user interface tooltip
- `scr_no_fulleval_tooltip`: user interface tooltip
- `99999`: 'cannot be calculated': uncalculated scores are not exchanged (CareSet business rule)
- `aSRI_0`: result without a score: aSRI is in neither source
- `aSRI_1`: result without a score: aSRI is in neither source
- `sDSI_XWESP_unique`: description of a score (0-10) that is in neither source
