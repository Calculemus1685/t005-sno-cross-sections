#!/usr/bin/env python3
"""The calculated cross-sections come from the arXiv text of Nakamura et al. 2001 (version 2). The journal later printed an erratum (Phys. Rev. C 73, 049904, 2006) that is not openly accessible.
Comparison with two calculations made after it: Shen et al. 2012 (arXiv:1205.4337 Table II) and Ando et al. 2020 (arXiv:1911.11307 Table I). -> results/calculation_check.json"""
import json
from pathlib import Path
import numpy as np
import propagate as p
col = {"NC nu": (0, "NC", 2.2246), "NC anti": (1, "NC", 2.2246), "CC nu": (2, "CC", 1.442), "CC anti": (3, "CC", 4.03)}
later = {"Shen 2012": {5: (.09561, .09363, .3427, .02831), 10: (1.104, 1.053, 2.680, 1.242), 20: (6.965, 6.285, 15.47, 9.562)},
         "Ando 2020": {5: (.09495, .09291, .3459, .02841), 10: (1.102, 1.048, 2.705, 1.242), 15: (3.373, 3.119, 7.716, 4.436), 20: (6.998, 6.301, 15.67, 9.563)}}     # 1e-42 cm2, NC nu, NC anti, CC nu, CC anti
out = {"note": "ours over theirs; ours = Nakamura 2001 x (Nakamura 2002 / Nakamura 2001), without radiative corrections", "ratio": {}}
def ours(k, e):
    c, kind, eth = col[k]; return float(p.sigma(c, kind, eth, False)(np.array(float(e))) * np.interp(e, p.nr["E_MeV"], p.nr[kind])) * 1e42
for n, t in later.items(): out["ratio"][n] = {str(e): {k: ours(k, e) / v[i] for i, k in enumerate(col)} for e, v in t.items()}
al = {k: [abs(d[k] - 1) for t in out["ratio"].values() for d in t.values()] for k in col}
out["largest_difference_percent"] = {q: 100 * max(max(al[f"{q} nu"]), max(al[f"{q} anti"])) for q in ("NC", "CC")}
(Path(__file__).resolve().parents[1] / "results/calculation_check.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
