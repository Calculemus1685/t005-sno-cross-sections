#!/usr/bin/env python3
"""Is every published number used here really in the source named for it? Searches the text of the downloaded papers for code/source_quotes.txt
(paper key | regular expression that must occur | what it is). Scans without text were read as page images and are listed as such. Output: results/source_check.json (a few seconds)"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
rows = [[t.strip() for t in l.split(" | ")] for l in (ROOT / "code/source_quotes.txt").read_text().splitlines() if l.strip() and l[0] != "#"]
def text(k):
    f = ROOT / "literature/pdf" / k / "paper.pdf"
    r = [subprocess.run(["pdftotext", *o, str(f), "-"], capture_output=True, text=True, timeout=60).stdout for o in ([], ["-layout"])]
    return k, [re.sub(r"\s+", " ", t.replace("−", "-").replace("–", "-")) for t in r]
with ThreadPoolExecutor(8) as ex: T = dict(ex.map(text, sorted({r[0] for r in rows if r[1] != "IMAGE"})))
out, bad = [], 0
for k, pat, what in rows:
    if pat == "IMAGE": out.append({"paper": k, "what": what, "found": "read on the page image"}); continue
    m = next((m for m in (re.search(pat, t) for t in T[k]) if m), None); ok = m is not None; bad += not ok
    ctx = m.string[max(0, m.start() - 60):m.end() + 60] if ok else ""
    out.append({"paper": k, "what": what, "found": ok}); 
    if "-v" in sys.argv or not ok: print("ok     " if ok else "MISSING", k, "|", what, "|", ctx)
(ROOT / "results/source_check.json").write_text(json.dumps(out, indent=1)); n = sum(r["found"] is True for r in out)
print(n, "found in the text,", bad, "missing,", len(out) - n - bad, "read on page images"); sys.exit(bad > 0)
