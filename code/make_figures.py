#!/usr/bin/env python3
"""The three figures of the paper -> report/figures/*.pdf; the values drawn that are not in another result file -> results/figure_values.json"""
import json
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.optimize import least_squares
import propagate as p
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / "report/figures"; OUT.mkdir(parents=True, exist_ok=True)
L = lambda n: json.loads((ROOT / f"results/{n}.json").read_text()); V, E = L("variations"), L("energy_gap"); fv = {}
BL, OR, INK, GR, SH = "#257de0", "#f47230", "#191919", "#666666", "#e9eef5"
plt.rcParams.update({"font.size": 9, "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .7, "legend.frameon": False,
                     "legend.fontsize": 8, "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42})
save = lambda f, n: (f.savefig(OUT / f"{n}.pdf", bbox_inches="tight", metadata={"CreationDate": None}), plt.close(f))

# ---------- 1. cross-section against energy ----------
NCn = p.sigma(0, "NC", 2.2246); e = np.linspace(2.6, 15, 700); F0 = p.inv["2002 all three reactions"]["F0_NC"]
r5, r50, r95 = E["reactor NC, Bugey fuel"]["MeV_5_50_95"]; s5, s50, s95 = E["boron-8 NC, all energies (SNO)"]["MeV_5_50_95"]
f, (a, b) = plt.subplots(2, 1, figsize=(6.3, 6.6), sharex=True, gridspec_kw={"height_ratios": [1.15, 1], "hspace": .07})
for q in (a, b): q.axvspan(s5, s95, color=SH, lw=0, zorder=0); q.axvline(s50, color="#b9c6d6", lw=.8, zorder=0)
a.fill_between(e, .987 * NCn(e) * 1e42, 1.013 * NCn(e) * 1e42, color=BL, alpha=.35, lw=0)
a.plot(e, NCn(e) * 1e42, color=BL, lw=1.6, label="calculated, neutrinos (error 1.3%)"); a.plot(e, p.NCa(e) * 1e42, color=BL, lw=1.1, ls=(0, (4, 2)), label="calculated, antineutrinos")
m = (e > s5) & (e < s95); a.plot(e[m], F0 * NCn(e[m]) * 1e42, color=INK, lw=1.3, ls=":", label=f"rate that would remove SNO's effect (×{F0:.2f})")
N = {"ROV1991": ("Rovno 1991", "s"), "KRA2000": ("Krasnoyarsk 2000", "o"), "BUG2001": ("Bugey", "D")}
for (i, (n, mk)), x in zip(N.items(), (4.62, 5.0, 5.42)):
    r, d = p.R[i]["r"]["NC"], p.R[i]["err"]["NC"]; y = float(p.NCa(np.array(x))) * 1e42
    a.errorbar(x, r * y, yerr=d * y, fmt=mk, ms=5.5, color=OR, mec="white", mew=.6, elinewidth=1.3, capsize=2.5, label=n, zorder=4)
a.set_yscale("log"); a.set_ylim(2e-3, 12); a.set_ylabel(r"cross-section ($10^{-42}\,\mathrm{cm}^2$)"); a.legend(loc="lower right", fontsize=7.8)
a.text(s50 + .15, 7.3, "energies SNO used", color=GR, ha="left", fontsize=8.5)
b.axhline(1, color=BL, lw=1.4); b.axhspan(.987, 1.013, color=BL, alpha=.35, lw=0)
al = [("SRP1979", "Savannah River 1979", "^", 0), ("ROV1990", "Rovno 1990", "s", 0), ("KRA1990", "Krasnoyarsk 1990", "o", 0), ("ROV1991", "Rovno 1991", "s", 1), ("KRA2000", "Krasnoyarsk 2000", "o", 1), ("BUG2001", "Bugey", "D", 1), ("KRA2002a", "Krasnoyarsk 2002 (abstract)", "o", 0)]
xs = np.linspace(3.35, 5.63, len(al)); short = ["SR", "R90", "K90", "R91", "K00", "B", "K02"]
b.plot([r5, r95], [.17, .17], color=OR, lw=2.2, solid_capstyle="butt"); b.plot(r50, .17, "|", color=INK, ms=8, mew=1.4)
b.text(r95 + .12, .17, "energies reactors tested", ha="left", va="center", fontsize=8, color=GR)
for x, (i, n, mk, main), t in zip(xs, al, short):
    r, d = p.R[i]["r"]["NC"], p.R[i]["err"]["NC"]; b.errorbar(x, r, yerr=d, fmt=mk, ms=5.5, color=OR, mfc=OR if main else "white", mec=OR if not main else "white", mew=1.1 if not main else .6, elinewidth=1.3, capsize=2.5, zorder=4)
    up = al.index((i, n, mk, main)) % 2; b.text(x, r + d + .06 if up else r - d - .06, t, ha="center", va="bottom" if up else "top", fontsize=7.6, color=INK)
F2, F3 = (p.inv["2002 all three reactions"][k] for k in ("F2_NC", "F3_NC"))
for v, t in ((F0, f"effect gone ({F0:.2f})"), (F2, f"2 standard deviations left ({F2:.2f})"), (F3, f"3 standard deviations left ({F3:.2f})")):
    b.plot([s5, s95], [v, v], color=INK, lw=1.2, ls=":" if v == F0 else (0, (5, 2))); b.text(s95 - .1, v + .05, t, ha="right", fontsize=8)
b.text(14.95, 1.05, "calculated", ha="right", fontsize=8, color=GR)
b.set_ylim(0, 3.3); b.set_xlim(2.6, 15); b.set_xlabel("neutrino energy (MeV)"); b.set_ylabel("measured / calculated")
save(f, "cross_section")

# ---------- 2. two named cases: SNO's three rates, Bugey's single neutrons ----------
u = p.obs; err = np.sqrt(np.diag(p.C02)); order = [1, 2, 0]; nm = ["neutral\ncurrent", "electron\nscattering", "charged\ncurrent"]
free, _ = p.gls(p.C02); A1 = np.ones((3, 1)); Ci = np.linalg.inv(p.C02); only = float((A1.T @ Ci @ u)[0] / (A1.T @ Ci @ A1)[0, 0])
chi_only = float((u - only) @ Ci @ (u - only))
def h0(prior):                                            # electron neutrinos only, rates free within the measured errors (terms in k, as in propagate.py)
    m, C = prior; Li, Lk = (np.linalg.inv(np.linalg.cholesky(q)) for q in (p.C02, C)); fun = lambda q: np.r_[Li @ (u - p.pred(q[:1], q[1:])), Lk @ (q[1:] - m)]
    s = min((least_squares(fun, [f0, *k0]) for f0 in (1.8, 2.5, 4) for k0 in ((1, 1), (2, .7))), key=lambda s: s.cost); return s.x, 2 * s.cost
q, chi_m = h0((p.m1, p.V1)); pm = p.pred(q[:1], q[1:])
fv["SNO"] = {"flux_unit": "1e6 per cm2 s", "two_fluxes": {"phi_e": free[0], "phi_mutau": free[1], "prediction_CC_NC_ES": p.pred(free, np.ones(2)).tolist()},
             "only_electron_calculated_rates": {"phi_e": only, "chi2": chi_only}, "only_electron_measured_rates": {"phi_e": float(q[0]), "k_NC": float(q[1]), "k_CC": float(q[2]), "prediction_CC_NC_ES": pm.tolist(), "chi2": chi_m}}
f, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.5), gridspec_kw={"width_ratios": [2.3, 1], "wspace": .3}); w = .3
for j, i in enumerate(order):
    t = p.pred(free, np.ones(2))[i]
    a.plot([j - w, j + w], [t, t], color=BL, lw=2, zorder=2); a.plot([j - w, j + w], [only, only], color=INK, lw=1.4, ls=":", zorder=2); a.plot([j - w, j + w], [pm[i], pm[i]], color=GR, lw=1.6, ls=(0, (5, 2)), zorder=2)
    a.errorbar(j, u[i], yerr=err[i], fmt="o", color=OR, ms=6, mec="white", mew=.6, capsize=3, elinewidth=1.4, zorder=4)
a.set_xticks(range(3), nm); a.set_xlim(-.6, 2.6); a.set_ylim(0, 8.6); a.set_ylabel(r"flux from counts ($10^6\,\mathrm{cm}^{-2}\,\mathrm{s}^{-1}$)"); a.set_title("SNO 2002", fontsize=9.5, loc="left")
a.legend(handles=[Line2D([], [], color=OR, marker="o", ls="", ms=6, mec="white"), Line2D([], [], color=BL, lw=2), Line2D([], [], color=INK, lw=1.4, ls=":"), Line2D([], [], color=GR, lw=1.6, ls=(0, (5, 2)))],
         labels=["measured", "electron and other neutrinos", "only electron neutrinos, calculated rates", "only electron neutrinos, reactor rates"], loc="upper right", fontsize=7.6)
B = V["Bugey_single_neutrons_per_day"]; ob, ex, no = B["observed"], B["expected_calculated_rate"], B["expected_if_k_NC_removes_the_effect"]
b.plot([-.3, .3], [ex, ex], color=BL, lw=2); b.plot([-.3, .3], [no, no], color=INK, lw=1.4, ls=":"); b.errorbar(0, ob[0], yerr=ob[1], fmt="o", color=OR, ms=6, mec="white", mew=.6, capsize=3, elinewidth=1.4, zorder=4)
b.text(0, no + 2.5, "NC rate three times\nthe calculated one", ha="center", fontsize=7.8); b.text(0, ex - 4, "calculated rate", ha="center", va="top", fontsize=7.8); b.text(0, ob[0] + 5, "measured", ha="center", fontsize=7.8)
b.set_xlim(-.6, .6); b.set_ylim(0, 108); b.set_xticks([]); b.set_ylabel("single neutrons per day"); b.set_title("Bugey reactor", fontsize=9.5, loc="left"); save(f, "two_cases")

# ---------- 3. all variations ----------
v = {r["variation"]: r for r in V["variations"]}; z = lambda n: v[n]["Z_2002"]
T = [("fixed in advance", "main result", "b1", "b2")] + [("", t, f"b1, {k}", f"b2, {k}") for t, k in (
    ("reactor flux error doubled to 10%", "flux 10% instead of 5%"), ("energy step error doubled to 6%", "extrapolation 6% instead of 3%"), ("both doubled", "both doubled"),
    ("SNO systematics independent", "SNO systematics independent between reactions"), ("SNO systematics fully correlated", "SNO systematics fully correlated"),
    ("deviation grows with energy as in the theory", "deviation from theory grows as L1,A demands"))]
C = {n: p.cases[n]["2002"]["Z"] for n in p.cases}
T += [("", "other reactor spectrum", C["b1, Kopeikin spectrum"], C["b2, Kopeikin spectrum"]), ("", "rates printed by Bugey", C["b1 with Bugey 3.29, 1.10"], C["b2 with Bugey 3.29, 1.10"]), ("", "centred on the calculated rates", C["b1 centred on 1"], C["b2 centred on 1"]),
      ("", "Savannah River included", C["b1 with Savannah River"], None), ("", "Krasnoyarsk 2002, first abstract", C["b1 with KRA2002a"], None), ("", "Krasnoyarsk 2002, second abstract", C["b1 with KRA2002b"], None)]
T += [("added later", "SNO systematics opposite in NC and CC", "b1, SNO systematics: NC opposite to CC and scattering", "b2, SNO systematics: NC opposite to CC and scattering"),
      ("", "SNO systematics as a share of the true rate", "b1, SNO systematics as a share of the true rate", "b2, SNO systematics as a share of the true rate"),
      ("", "NC and CC errors of a reactor: correlation $-0.99$", "b1, NC and CC errors of one reactor: -0.99", "b2, NC and CC errors of one reactor: -0.99"),
      ("", "NC and CC errors of a reactor: correlation $+0.99$", "b1, NC and CC errors of one reactor: +0.99", "b2, NC and CC errors of one reactor: +0.99"),
      ("", "three reactor experiments fully correlated", "b1, errors of the three reactor experiments fully correlated", None),
      ("", "without Rovno", "without Rovno", None), ("", "without Krasnoyarsk", "without Krasnoyarsk", None), ("", "without Bugey", "without Bugey", None),
      ("", "printed Bugey rates and other spectrum", None, "b2, printed Bugey rates and Kopeikin spectrum"),
      ("", "measured energy drift, common to both reactions", "b1, extrapolation error from the measured drift of CC, common to both reactions", "b2, extrapolation error from the measured drift of CC, common to both reactions"),
      ("", "measured energy drift, independent", "b1, extrapolation error from the measured drift of CC, independent", "b2, extrapolation error from the measured drift of CC, independent"),
      ("", "Bugey neutron pairs: detection probability 0 or 0.41", "b1, Bugey neutron pairs, detection probability 0 or 0.41", "b2, Bugey neutron pairs, detection probability 0 or 0.41"),
      ("", "Bugey neutron pairs: spread as at Rovno", "b1, Bugey neutron pairs, spread as at Rovno", "b2, Bugey neutron pairs, spread as at Rovno"),
      ("", "four unfavourable choices at once", "b1 with four unfavourable choices, pairs: spread as at Rovno", None), ("", "the same with the measured energy drift", "b1 with four unfavourable choices, pairs: spread as at Rovno, extrapolation error from the measured drift", None),
      ("", "without Bugey, the other three choices", "without Bugey, three unfavourable choices", None), ("", "the same with the measured drift", "without Bugey, three unfavourable choices, extrapolation error from the measured drift", None)]
g = lambda k: None if k is None else k if isinstance(k, float) else z(k)
f, a = plt.subplots(figsize=(6.3, 6.9)); y = 0; ticks, labs = [], []; fv["variations_drawn"] = {}
for h, t, k1, k2 in T:
    if h: a.text(1.72, y - .15, h, fontsize=8.5, style="italic", color=GR, ha="left"); y += 1
    z1, z2 = g(k1), g(k2); fv["variations_drawn"][t] = [z1, z2]
    if z1 and z2: a.plot([z2, z1], [y, y], color="#dcdcdc", lw=1, zorder=1)
    if z1: a.plot(z1, y, "o", color=BL, ms=6, zorder=3)
    if z2: a.plot(z2, y, "D", mfc="white" , mec=OR, mew=1.5, ms=5.2, zorder=3)
    ticks.append(y); labs.append(t); y += 1
a.axvline(3, color=INK, lw=1.1, ls=(0, (5, 2))); a.axvline(5.3, color=GR, lw=.9, ls=":"); a.text(3.02, -1.1, "limit fixed in advance", fontsize=8, ha="center"); a.text(5.3, -1.1, "SNO published", fontsize=8, ha="center", color=GR)
a.set_yticks(ticks, labs, fontsize=8); a.tick_params(axis="y", length=0); a.set_ylim(y - .3, -.8); a.set_xlim(1.7, 5.7); a.set_xlabel("standard deviations against “only electron neutrinos arrive” (SNO 2002)")
a.legend(handles=[Line2D([], [], color=BL, marker="o", ls="", ms=6), Line2D([], [], mec=OR, mfc="white", mew=1.5, marker="D", ls="", ms=5.2)], labels=["mean of three reactors", "Bugey alone"], loc="center left", bbox_to_anchor=(-.01, .80), fontsize=7.2, handlelength=1, handletextpad=.4)
save(f, "variations")
(ROOT / "results/figure_values.json").write_text(json.dumps(fv, indent=1, default=float)); print(json.dumps(fv, indent=1, default=float))
