#!/usr/bin/env python3
"""Additions after the external review: the joint fit written out, goodness of fit of the null hypothesis, a change confined to energies above 8 MeV, neutron pairs at Bugey.
After the fact; nothing here enters the verdict. Output: results/joint_fit.json (about 30 s)"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.stats import chi2, norm
import pairs
import propagate as p
ROOT = Path(__file__).resolve().parents[1]; out = {}
Zm = lambda pr, **k: min(p.z02(pr, lg, **k) for lg in (False, True))
E = json.loads((ROOT / "results/energy_gap.json").read_text()); above = E["boron-8 NC, all energies (SNO)"]["share_above_8MeV"]
base = {"a": p.Ka, "b1": (p.m1, p.V1), "b2": (p.m2, p.V2), "b3": p.b3}

# ---------- 1. what goes into the fit; order CC, NC, ES for fluxes and NC, CC for k ----------
out["inputs"] = {"order_fluxes": ["CC", "NC", "ES"], "observed": p.obs.tolist(), "covariance": p.C02.tolist(), "stat": p.Cstat.tolist(), "syst": p.Csys.tolist(), "epsilon": p.eps, "order_k": ["NC", "CC"],
                 "k": {n: {"mean": np.asarray(m).tolist(), "covariance": np.asarray(V).tolist()} for n, (m, V) in base.items()}}

# ---------- 2. minimum chi-squared of both hypotheses; goodness of fit of the null, which contains no other neutrino type ----------
two = lambda pval: float(norm.isf(pval / 2)); fit = {}
for n, pr in base.items():
    fit[n] = {}
    for lab, lg in (("k", False), ("ln k", True)):
        h0, h1 = (p.zfit(p.obs, p.C02, p.pred, nf, pr, lg) for nf in (1, 2)); pv = float(chi2.sf(h0, 2))
        fit[n][lab] = {"chi2_null": h0, "dof_null": 2, "chi2_two_fluxes": h1, "dof_two_fluxes": 1, "Z": float(np.sqrt(h0 - h1)), "p_goodness_of_fit_null": pv, "as_two_sided_standard_deviations": two(pv)}
out["fit"] = fit
# the alternative with another response of the other types: none in electron scattering, or a flavour-blind one
def zeps(pr, e): m = lambda f, k: np.array([k[1] * f[0], k[0] * (f[0] + (f[1] if len(f) > 1 else 0)), f[0] + e * (f[1] if len(f) > 1 else 0)]); return Zm(pr, model=m)
out["Z_for_other_response_in_electron_scattering"] = {n: {str(e): zeps(base[n], e) for e in (0., p.eps, 2 * p.eps)} for n in ("b1", "b2")}

# ---------- 3. a change of the neutral-current rate confined to energies above 8 MeV: invisible to the reactor analysis ----------
F0 = p.inv["2002 all three reactions"]["F0_NC"]; mult = lambda total: 1 + (total - 1) / above
def z_above(n, m): g = 1 + (m - 1) * above; d = np.array([g, 1.]); q, V = base[n]; return Zm((q * d, V * np.outer(d, d)))
out["above_8_MeV"] = {"share": above, "multiplier_effect_gone_unit_rate_below": mult(F0), "multiplier_effect_gone_reactor_mean_below": mult(F0 / p.m1[0]),
                      "multiplier_Z3": {n: float(brentq(lambda m: z_above(n, m) - 3, 1, 4, xtol=1e-4)) for n in ("b1", "b2")}}

# ---------- 4. neutron pairs at Bugey (code/pairs.py): how much spread of the detection probability can the result bear? ----------
def zf(n, f): p.R["BUGf"] = pairs.entry(p.R["BUG2001"], f); return Zm(p.kcov(["ROV1991", "KRA2000", "BUGf"] if n == "b1" else ["BUGf"])[:2])
n1 = pairs.rates(1.)[0]; assert np.allclose(n1, [88.1, 29.4], rtol=.01)      # the printed rates
fs = {"none": 1., **pairs.F, "0 or 1, limit of any probability": 1 / pairs.E1}
out["bugey_pairs"] = {"meaning": "f = mean of the squared over the square of the mean detection probability; NC and CC change of the Bugey rates; Z",
    "cases": {lab: {"f": f, "mean_square_over_mean": f * pairs.E1, "NC_change": float(pairs.rates(f)[0][0] / n1[0] - 1), "CC_change": float(pairs.rates(f)[0][1] / n1[1] - 1), "b1": zf("b1", f), "b2": zf("b2", f)} for lab, f in fs.items()},
    "f_at_which_Z_is_3": {n: float(brentq(lambda f: zf(n, f) - 3, 1, 1 / pairs.E1, xtol=1e-3)) for n in ("b1", "b2")}}
# ---------- 5. second review: what "effect gone" leaves behind; cross-sections exact, NC times F0 ----------
W = np.linalg.inv(p.C02); r5 = {}
for lab, A in (("chi2_only_electron_neutrinos", np.array([[1.], [F0], [1.]])), ("chi2_two_fluxes", np.array([[1., 0], [F0, F0], [1, p.eps]]))):
    x = np.linalg.solve(A.T @ W @ A, A.T @ W @ p.obs); r5[lab] = float((p.obs - A @ x) @ W @ (p.obs - A @ x))
out["NC_factor_effect_gone"] = {"F0": F0, **r5, "p_if_the_factor_were_fixed_beforehand_2_dof": float(chi2.sf(r5["chi2_only_electron_neutrinos"], 2))}
(ROOT / "results/joint_fit.json").write_text(json.dumps(out, indent=1, default=float)); print(json.dumps(out, indent=1, default=float))
