"""Download the openly readable sources and log URL, date, bytes and SHA-256.

Reads code/sources.csv (columns: key, url, file, what). Files go to literature/pdf/<key>/,
which is not published. A failed download is logged with its error, never skipped silently.
Usage: python fetch_literature.py [key ...]      default: all sources not on disk yet
"""
import csv, datetime, hashlib, json, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "data" / "download_log.json"
log = json.loads(LOG.read_text()) if LOG.exists() else {}
want = set(sys.argv[1:])
for row in csv.DictReader((ROOT / "code" / "sources.csv").open()):
    key = row["key"]
    out = ROOT / "literature" / "pdf" / key / row["file"]
    if (want and key not in want) or (not want and out.exists()):
        continue
    out.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(["curl", "-sSL", "-m", "180", "-A", "research-fetch/1.0",
                        "-w", "%{http_code}", "-o", str(out), row["url"]],
                       capture_output=True, text=True)
    entry = {"url": row["url"], "what": row["what"], "http": p.stdout[-3:],
             "date": datetime.datetime.now().isoformat(timespec="seconds")}
    data = out.read_bytes() if out.exists() else b""
    entry["bytes"] = len(data)
    if p.stdout[-3:] == "200" and data:
        entry["file"] = str(out.relative_to(ROOT))
        entry["sha256"] = hashlib.sha256(data).hexdigest()
        if data[:4] == b"%PDF":
            subprocess.run(["pdftotext", "-layout", str(out), str(out.with_suffix(".txt"))])
        elif out.suffix == ".pdf":
            entry["error"] = "not a PDF: " + repr(data[:60])
    else:
        entry["error"] = p.stderr.strip()[:300] or "HTTP " + p.stdout[-3:]
        out.unlink(missing_ok=True)
    log[key] = entry
    LOG.write_text(json.dumps(log, indent=1, ensure_ascii=False))
    print(key, entry["http"], entry["bytes"], entry.get("error", ""))
    time.sleep(3)
