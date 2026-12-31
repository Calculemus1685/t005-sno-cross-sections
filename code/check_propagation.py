#!/usr/bin/env python3
"""Independent check of propagate.py: the same significances from a brute-force grid in k_NC and k_CC, fluxes solved in closed form.
Output: results/propagation_check.json"""
import json
from pathlib import Path
import numpy as np
import propagate as p
ROOT = Path(__file__).resolve().parents[1]
g = np.geomspace(.1, 4, 1200); N, C = np.meshgrid(g, g, indexing="ij"); W = np.linalg.inv(p.C02)
def chi(nflux):
    cols = [np.stack([C, N, np.ones_like(N)], -1)] + ([np.stack([0 * N, N, p.eps * np.ones_like(N)], -1)] if nflux == 2 else [])
    B = np.stack(cols, -1); M = np.einsum("...ia,ij,...jb->...ab", B, W, B); v = np.einsum("...ia,ij,j->...a", B, W, p.obs)
    return p.obs @ W @ p.obs - np.einsum("...a,...a", v, np.linalg.solve(M, v[..., None])[..., 0])
X1, X2 = chi(1), chi(2); res = {}
for name, (m, V) in {"b1 reactor mean": (p.m1, p.V1), "b2 Bugey alone": (p.m2, p.V2), "b3 CC from Los Alamos": p.b3}.items():
    for lab, d, Q in (("Z_k", np.stack([N - m[0], C - m[1]], -1), V), ("Z_lnk", np.stack([np.log(N / m[0]), np.log(C / m[1])], -1), V / np.outer(m, m))):
        pr = np.einsum("...a,ab,...b", d, np.linalg.inv(Q), d); z = float(np.sqrt((X1 + pr).min() - (X2 + pr).min()))
        i = np.unravel_index((X1 + pr).argmin(), N.shape)
        res[f"{name} {lab}"] = {"grid": z, "fit": p.cases[name]["2002"][lab], "k_NC_k_CC_at_H0": [float(N[i]), float(C[i])]}
assert all(abs(v["grid"] - v["fit"]) < .02 for v in res.values()), res
(ROOT / "results/propagation_check.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))

# how close the single-experiment case is to the threshold: two allowed choices at once; and the Kopeikin table as parsed
assert p.kop[2.0] == (1.25, 1.54) and abs(p.kop[8.0][0] - 1.54e-3) < 1e-9 and abs(p.kop[4.0][1] - .421) < 1e-9 and abs(p.kop[7.0][1] - 1.99e-2) < 1e-9, p.kop
edge = {}
for lab, i, alt in (("after erratum, Huber-Mueller", "BUG2001", p.calc), ("after erratum, Kopeikin", "BUG2001", p.calc_k), ("printed rates, Huber-Mueller", "BUG1999f", p.calc), ("printed rates, Kopeikin", "BUG1999f", p.calc_k)):
    m, V, _ = p.kcov([i], alt=alt); edge[lab] = {"Z": min(p.z02((m, V), l) for l in (False, True)), "Z_with_SK2001": min(p.z02((m, V), l, (0, 1, 2, 3), p.yS, p.CS, model=p.pS) for l in (False, True))}
res["b2 edge"] = edge
(ROOT / "results/propagation_check.json").write_text(json.dumps(res, indent=1)); print(json.dumps(edge, indent=1))
