#!/usr/bin/env python3
"""Generate the BelRAI terminology (one CodeSystem, a few ValueSets) as FSH.

Inputs
  common_translations_3.2.0.json  BelRAI platform dictionary: codes, results, NL/FR/DE labels
  careset-codes.csv               code lists of the CareSet (see extract_careset.py): EN labels,
                                  score ranges, instruments, CAP domains

Outputs (do not edit by hand)
  input/fsh/codesystems/BeCSBelraiScore.fsh   every BelRAI code, with properties:
      kind       scale | cap | screener | result | instrument | cap-domain | category
      score      for a result: the score it is a result of
      low/high   for a scale: its range; for a range result: its bounds
      inCareSet  whether the CareSet lists the code (results are not listed by the CareSet)
  input/fsh/valuesets/BeVSBelrai*.fsh         value sets selecting by `kind`
                                              (one kind per code: tools match only the first value)
  generation-report.md                        what was left out, and what needs a decision

Rules
  - Scores, modules and results keep the platform key (the iCode the API sends), so aMAPLE rather
    than the CareSet's aMAPLe. Instruments, CAP domains and the category keep the CareSet code.
  - Labels are the platform's, English is the CareSet's. Nothing is translated here.
  - Every dictionary key must be emitted or listed as skipped; an unknown key stops the run.

Replaces the earlier generator (be-scoring), which emitted one CodeSystem and ValueSet per score.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

CANONICAL_VS = "https://www.ehealth.fgov.be/standards/fhir/terminology/ValueSet/"
NUM = r"\d+(?:\.\d+)?"
LANGS = ("nl", "fr", "de", "en")

# Result keys whose prefix is not the score's own key
RESULT_HEAD = {f"scr_{n}": f"section_{n}" for n in ("02", "03", "04", "05", "06")}
RESULT_HEAD.update({"scr_BIS_EPA": "bisEPA", "scr_BIS_PICT1": "bisPict1", "scr_BIS_pallzorg": "bisPallzorg"})
PALLIATIVE = "Palliative Screener"  # instrument that is also the Observation.code (CareSet business rule)
WHOLE_RESULTS = {
    "scr_fulleval": None, "scr_no_fulleval": None,  # screener total: the CareSet has no code yet
    "pscr_fulleval": PALLIATIVE, "pscr_no_fulleval": PALLIATIVE,
}
# Result keys that do not follow _N, _range_a_b or _interval_a_b: key -> (score, low, high)
IRREGULAR = {
    "sPURS_1_2": ("sPURS", 1, 2), "sPURS_4_5": ("sPURS", 4, 5), "sPURS_6_7_8": ("sPURS", 6, 8),
    "sFRAILTY_range_0_1_0_9": ("sFRAILTY", 0.1, 0.9),
}
SKIP = {
    **dict.fromkeys(["caps", "main", "scales", "screeners", "scr_main"], "user interface label"),
    **dict.fromkeys(["scr_fulleval_tooltip", "scr_no_fulleval_tooltip"], "user interface tooltip"),
    "99999": "'cannot be calculated': uncalculated scores are not exchanged (CareSet business rule)",
    "aSRI_0": "result without a score: aSRI is in neither source",
    "aSRI_1": "result without a score: aSRI is in neither source",
    "sDSI_XWESP_unique": "description of a score (0-10) that is in neither source",
}
PLACEHOLDER = {"BelRAI Screener total Code"}

VALUESETS = [  # name suffix, id suffix, title, description, kinds
    ("Scale", "scale", "BelRAI Scale", "BelRAI scales, used as `Observation.code`.", ["scale"]),
    ("CAP", "cap", "BelRAI CAP", "BelRAI Collaborative Action Plans (CAPs), used as `Observation.code`.", ["cap"]),
    ("Screener", "screener", "BelRAI Screener",
     "BelRAI Screener modules and the Palliative Screener, used as `Observation.code`.", ["screener"]),
    ("Score", "score", "BelRAI Score",
     "All BelRAI scales, CAPs and screener modules, used as `Observation.code`.", ["scale", "cap", "screener"]),
    ("Result", "result", "BelRAI Result",
     "Coded results of the BelRAI scales, CAPs and screeners, for example `cADL_2`.", ["result"]),
    ("Instrument", "instrument", "BelRAI Instrument", "BelRAI instruments, for example Home Care.", ["instrument"]),
    ("CAPDomain", "cap-domain", "BelRAI CAP Domain", "BelRAI CAP domains.", ["cap-domain"]),
]

PROPERTIES = [
    # string, not code: in R4 a property of type code must hold a code of this code system, and "scale" is not one.
    ("kind", "string", "What the code is: scale, cap, screener, result, instrument, cap-domain or category."),
    ("score", "code", "For a result, the scale, CAP or screener module it is a result of."),
    ("low", "decimal", "Lowest value: of the scale, or of the range a result stands for."),
    ("high", "decimal", "Highest value: of the scale, or of the range a result stands for."),
    ("inCareSet", "boolean", "Whether the CareSet BeScoreResultBelRai lists the code. "
                             "Not given for results, which the CareSet does not list."),
]


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def num(x):
    return f"{float(x):g}"


def code_token(c):
    return f'#"{c}"' if " " in c else f"#{c}"


class Concept:
    def __init__(self, code, kind, labels, in_careset=None, score=None, low=None, high=None, definition=None):
        self.code, self.kind, self.labels = code, kind, labels
        self.in_careset, self.score, self.low, self.high = in_careset, score, low, high
        self.definition = definition

    def fsh(self):
        out = [f"* {code_token(self.code)} {q(self.labels['nl'])}" + (f" {q(self.definition)}" if self.definition else "")]
        props = [("kind", "valueString", q(self.kind))]
        if self.score:
            props.append(("score", "valueCode", code_token(self.score)))
        for name in ("low", "high"):
            if getattr(self, name) is not None:
                props.append((name, "valueDecimal", num(getattr(self, name))))
        if self.in_careset is not None:
            props.append(("inCareSet", "valueBoolean", str(self.in_careset).lower()))
        for i, (c, t, v) in enumerate(props):
            out += [f"  * ^property[{i}].code = #{c}", f"  * ^property[{i}].{t} = {v}"]
        langs = [l for l in ("fr", "de", "en") if self.labels.get(l)]
        for i, l in enumerate(langs):
            out += [f"  * ^designation[{i}].language = #{l}", f"  * ^designation[{i}].value = {q(self.labels[l])}"]
        return out


def split_result(key):
    """(prefix, low, high) of a result key, low == high for a single value; None if not a result key."""
    if key in IRREGULAR:
        return IRREGULAR[key]
    m = re.fullmatch(rf"(.+)_(?:interval|range)_({NUM})_({NUM})", key)
    if m:
        return m[1], float(m[2]), float(m[3])
    m = re.fullmatch(rf"(.+)_({NUM})", key)
    if m:
        return m[1], float(m[2]), float(m[2])
    m = re.fullmatch(r"(scr_BIS_\w+)_(NA|NO)", key)
    return (m[1], None, None) if m else None


def labels_of(entry):
    return {l: clean(entry.get(l)) for l in LANGS}


def build(data, careset):
    keys = [k for k in data if not k.startswith("my_")]
    report = {"decisions": [], "label": [], "only_platform": []}
    by_kind = {}
    for r in careset:
        by_kind.setdefault(r["kind"], []).append(r)
    lower = {k.lower(): k for k in keys}
    used = set(SKIP)
    concepts = []

    # --- scores: every CareSet score, plus platform scores that have results
    heads = {}
    for kind in ("scale", "cap", "screener"):
        for r in by_kind[kind]:
            code = r["code"]
            if code in PLACEHOLDER:
                continue
            key = code if code in data else lower.get(code.lower())
            if key is None:
                sys.exit(f"CareSet code {code} is not in the platform dictionary")
            if key != code:
                report["decisions"].append(f"`{code}` (CareSet) is `{key}` on the platform; the platform code is used.")
            heads[key] = (kind, r)
    # a CareSet score such as section_02 also looks like a result key, so it is excluded here
    prefixes = {split_result(k)[0] for k in keys if k not in SKIP and k not in heads and split_result(k)}
    for p in prefixes:
        key = RESULT_HEAD.get(p, p)
        if key in data and key not in heads:
            heads[key] = ("cap" if key.startswith("c") else "screener" if key.startswith("bis") else "scale", None)

    order = {"scale": 0, "cap": 1, "screener": 2}
    for key in sorted(heads, key=lambda k: (order[heads[k][0]], k)):
        kind, r = heads[key]
        lab = labels_of(data[key])
        rng = None
        if r is None:
            report["only_platform"].append((key, kind, lab["nl"]))
        else:
            if kind == "scale":  # the CareSet uses the English scale name in every language
                if not lab["en"] and r["nl"] == r["fr"] == r["de"]:
                    lab["en"] = lab["nl"]
                rng = re.fullmatch(rf"({NUM})-({NUM})", r["range"])
                if not rng:
                    report["decisions"].append(f"`{key}`: the CareSet gives no usable range ({r['range'] or 'empty'}).")
            else:
                lab["en"] = lab["en"] or r["en"]
            for l in ("nl", "fr", "de"):
                if r[l] and re.sub(r"\W", "", r[l]).lower() != re.sub(r"\W", "", lab[l]).lower():
                    report["label"].append((key, l, lab[l], r[l]))
        definition = None
        if key + "_unique" in data:
            definition = clean(data[key + "_unique"].get("nl"))
            used.add(key + "_unique")
        concepts.append(Concept(key, kind, lab, r is not None,
                                low=rng[1] if rng else None, high=rng[2] if rng else None, definition=definition))
        used.add(key)

    # --- results
    results, with_results = [], set()
    for key in keys:
        if key in used:
            continue
        if key in WHOLE_RESULTS:
            score, low, high = WHOLE_RESULTS[key], None, None
        else:
            parts = split_result(key)
            if not parts:
                continue
            score, low, high = RESULT_HEAD.get(parts[0], parts[0]), parts[1], parts[2]
            if score not in heads:
                sys.exit(f"{key}: no score {score}")
        lab = labels_of(data[key])
        for l in LANGS:
            if lab[l].upper() == "N/A":  # the platform has no label: only the bounds are known
                lab[l] = f"{num(low)}-{num(high)}" if l == "nl" else ""
        sort = (score or "", 1e9 if low is None else low, key)
        results.append((sort, Concept(key, "result", lab, score=score, low=low, high=high)))
        with_results.add(score)
        used.add(key)
    concepts += [c for _, c in sorted(results, key=lambda r: r[0])]
    report["no_result"] = [h for h in sorted(heads) if h not in with_results]

    # --- instruments, CAP domains, category (CareSet codes)
    domain_key = {clean(data[k]["nl"]): k for k in keys if k.startswith("cap_domain_")}
    for kind in ("instrument", "cap-domain", "category"):
        for r in by_kind[kind]:
            if kind == "cap-domain":
                k = domain_key.get(r["nl"])
                if not k:
                    sys.exit(f"CAP domain {r['code']}: no platform key with label {r['nl']!r}")
                used.add(k)
            concepts.append(Concept(r["code"], kind, {l: r[l] for l in LANGS}, True))

    unhandled = [k for k in keys if k not in used]
    if unhandled:
        sys.exit(f"dictionary keys neither emitted nor skipped: {unhandled}")
    if len({c.code.lower() for c in concepts}) != len(concepts):
        sys.exit("codes are not unique")
    empty = [c.code for c in concepts if not c.labels["nl"]]
    if empty:
        sys.exit(f"concepts without a display: {empty}")
    struck = [f"`{r['code']}`" for r in careset if r["struck"]]
    if struck:
        report["decisions"].append(
            "Struck-through English label in the CareSet, code and label kept for now: " + ", ".join(struck) + ".")
    return concepts, report, len(keys)


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", type=Path, default=Path("common_translations_3.2.0.json"))
    ap.add_argument("--careset", type=Path, default=Path("careset-codes.csv"))
    ap.add_argument("--out", type=Path, default=Path("input/fsh"))
    ap.add_argument("--report", type=Path, default=Path("generation-report.md"))
    a = ap.parse_args()
    data = json.loads(a.input.read_text(encoding="utf-8"))
    with a.careset.open(encoding="utf-8", newline="") as f:
        careset = list(csv.DictReader(f))
    concepts, rep, n_keys = build(data, careset)

    head = [f"// Generated from {a.input.name} and {a.careset.name} by generate_codesystems.py.",
            "// Do not edit by hand - re-run the script to regenerate.", ""]
    cs = head + [
        "CodeSystem: BeCSBelraiScore", "Id: be-cs-belrai-score", 'Title: "BelRAI Score Code System"',
        'Description: "BelRAI codes: scales, CAPs and screener modules, their coded results, and the instruments '
        'and CAP domains. The `kind` property tells them apart."',
        "* ^language = #nl", "* ^status = #active", "* ^experimental = false",
        "* ^caseSensitive = true", "* ^content = #complete"]
    for i, (c, t, d) in enumerate(PROPERTIES):
        cs += [f"* ^property[{i}].code = #{c}", f"* ^property[{i}].type = #{t}", f"* ^property[{i}].description = {q(d)}"]
    for c in concepts:
        cs += c.fsh()
    write(a.out / "codesystems/BeCSBelraiScore.fsh", cs)

    for suffix, id_, title, desc, kinds in VALUESETS:
        write(a.out / f"valuesets/BeVSBelrai{suffix}.fsh", head + [
            f"ValueSet: BeVSBelrai{suffix}", f"Id: be-vs-belrai-{id_}", f'Title: "{title} Value Set"',
            f"Description: {q(desc)}", f'* ^url = "{CANONICAL_VS}be-vs-belrai-{id_}"',
            "* ^status = #active", "* ^experimental = false"]
            + [f'* include codes from system BeCSBelraiScore where kind = "{k}"' for k in kinds]
            + ([f"* BeCSBelraiScore{code_token(PALLIATIVE)}"] if "screener" in kinds else []))

    kinds = ("scale", "cap", "screener", "result", "instrument", "cap-domain", "category")
    count = {k: sum(c.kind == k for c in concepts) for k in kinds}
    md = ["# Generation report", "",
          f"{len(concepts)} codes from {n_keys} dictionary keys (`my_*` left out) and {len(careset)} CareSet rows.", "",
          "| Kind | Codes |", "|---|---|"] + [f"| {k} | {v} |" for k, v in count.items()]
    md += ["", f"`{PALLIATIVE}` is an instrument; the screener and score value sets also include it, as it is a code of its own.", "", "## To decide", ""]
    md += [f"- {d}" for d in rep["decisions"]]
    md += ["- `BelRAI Screener total Code` in the CareSet is a placeholder: not emitted. "
           "`scr_fulleval` and `scr_no_fulleval` have no `score` until it exists.",
           "- `LTFC` is kept as the CareSet's table writes it; its text says LTCF.",
           "- Neither source says which domain a CAP belongs to.",
           "- Range results of `sBMI` share their bounds (18.5-25, 25-27): the source does not say which side is inclusive."]
    md += ["", "## On the platform, not in the CareSet", ""]
    md += [f"- `{c}` ({k}): {l}" for c, k, l in rep["only_platform"]]
    md += ["", "## Scores without coded results", "", ", ".join(f"`{c}`" for c in rep["no_result"])]
    md += ["", "## Label differences (platform label used)", "", "| Code | Language | Platform | CareSet |", "|---|---|---|---|"]
    md += [f"| {c} | {l} | {p} | {s} |" for c, l, p, s in rep["label"]]
    md += ["", "## Dictionary keys left out", ""] + [f"- `{k}`: {v}" for k, v in SKIP.items() if k in data]
    write(a.report, md)
    print(len(concepts), count)


if __name__ == "__main__":
    main()
