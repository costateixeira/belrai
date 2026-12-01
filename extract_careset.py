#!/usr/bin/env python3
"""Extract the BelRAI code lists from the CareSet BeScoreResultBelRai document into careset-codes.csv.

Usage: python extract_careset.py "CareSet.BeScoreResultBelRai.V0.1.NL.docx"

Labels are copied as written (whitespace normalised). The `struck` column lists the label columns
that contain struck-through text, so that a reviewer can decide what the strike-through means.
"""
import csv
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

# Header row of each code table -> (kind, label column names, range column name or None)
TABLES = {
    ("Code", "Display EN", "Display NL", "Display FR"): ("instrument", ["en", "nl", "fr"]),
    ("Code", "Display NL", "Display FR", "DISPLAY DE", "Range"): ("scale", ["nl", "fr", "de", "range"]),
    ("BELRAI Code", "Display EN", "Display NL", "Display FR", "Display DE"): ("cap", ["en", "nl", "fr", "de"]),
    ("Code", "Display EN", "Display NL", "Display FR", "Display DE"): ("cap-domain", ["en", "nl", "fr", "de"]),
    ("BelRAI Code", "EN", "NL", "FR", "DE"): ("screener", ["en", "nl", "fr", "de"]),
    ("Category", "NL", "FR"): ("category", ["nl", "fr"]),
}


def cell(tc):
    text, struck = "", False
    for p in tc.iter(W + "p"):
        for r in p.iter(W + "r"):
            t = "".join(n.text or "" for n in r.iter(W + "t"))
            mark = r.find(f"{W}rPr/{W}strike")
            if t.strip() and mark is not None and mark.get(W + "val") not in ("0", "false"):
                struck = True
            text += t
    return re.sub(r"\s+", " ", text).strip(), struck


def main(path):
    body = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    out, found = [], set()
    for tbl in body.iter(W + "tbl"):
        rows = [[cell(tc) for tc in tr.findall(W + "tc")] for tr in tbl.findall(W + "tr")]
        header = tuple(t for t, _ in rows[0]) if rows else ()
        if header not in TABLES:
            continue
        kind, cols = TABLES[header]
        found.add(kind)
        for row in rows[1:]:
            if not row[0][0]:
                continue
            rec = {"kind": kind, "code": row[0][0]}
            rec.update({c: t for c, (t, _) in zip(cols, row[1:])})
            rec["struck"] = " ".join(c for c, (_, s) in zip(["code"] + cols, row) if s)
            out.append(rec)
    missing = {k for k, _ in TABLES.values()} - found
    if missing:
        sys.exit(f"tables not found: {sorted(missing)}")
    with open("careset-codes.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["kind", "code", "en", "nl", "fr", "de", "range", "struck"], lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    for k in sorted(found):
        print(k, sum(r["kind"] == k for r in out))


if __name__ == "__main__":
    main(sys.argv[1])
