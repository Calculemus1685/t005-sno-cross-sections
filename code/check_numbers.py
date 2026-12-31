#!/usr/bin/env python3
"""Every number meant for the paper, recomputed from results/ and data/ and compared with the value as it will be printed (tolerance: half a unit of the last printed digit).
Reads code/paper_claims.txt (id | printed value | expression), writes results/paper_numbers.json; exit code 1 if one differs"""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; L = lambda f: json.loads((ROOT / f).read_text())
P, V, K, E, B, C = (L(f"results/{n}.json") for n in ("propagation", "variations", "propagation_check", "energy_gap", "reactor_checks", "coverage"))
G, W, JF = (L(f"results/{n}.json") for n in ("figure_values", "calculation_check", "joint_fit"))
S, D, X = L("data/sno_published.json"), {m["id"]: m for m in L("data/direct_measurements.json")["measurements"]}, L("data/propagation_inputs.json")
case = lambda n, y="2002": P["cases"][n][y]["Z"]
km = lambda n, i: P["cases"][n]["k_mean_NC_CC"][i]
ke = lambda n, i: P["cases"][n]["k_err_NC_CC"][i]
def var(n, y="Z_2002"): return next(r[y] for r in V["variations"] if r["variation"] == n)
rk = lambda i, q, f="r": P["measured_over_calculated"][i][f][q]
inv, pair, es, dr = P["inverted"], P["post_hoc_pairs_with_SK2001"], P["electron_scattering_against_solar_models"], V["energy_drift_of_NC_needed"]
cov = lambda c, l, f: C[c]["levels"][l][f]
out, bad = {}, 0
for n, line in enumerate((ROOT / "code/paper_claims.txt").read_text().splitlines(), 1):
    line = line.strip()
    if not line or line[0] == "#": continue
    k, s, e = (t.strip() for t in line.split(" | ", 2)); assert k not in out, f"line {n}: {k} twice"
    try: v = float(eval(e))
    except Exception as x: v = None; print(f"line {n} {k}: {type(x).__name__} {x}")
    m, _, ex = s.partition("e"); tol = .5 * 10.0**(int(ex or 0) - (len(m.split(".")[1]) if "." in m else 0)) * 1.0001
    ok = v is not None and abs(v - float(s)) <= tol; bad += not ok; out[k] = {"printed": s, "value": v, "source": e, "ok": ok}
    if not ok: print(f"DIFFERS {k:45s} printed {s}, results give {v}")
(ROOT / "results/paper_numbers.json").write_text(json.dumps(out, indent=1)); print(len(out), "numbers checked,", bad, "differ"); sys.exit(bad > 0)
