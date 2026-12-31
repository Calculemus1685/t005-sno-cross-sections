#!/usr/bin/env python3
"""Self-examination: how the significances of propagate.py move when correlations, errors and the step in energy are treated differently.
Nothing here changes the verdict (METHOD.md section 6). Output: results/variations.json, results/variations.csv (about 25 s on 10 cores)"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(v, "1")   # small matrices; the processes below do the work
import csv, json, multiprocessing as mp
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares, brentq
import propagate as p
import pairs
from energy_gap import b8
ROOT = Path(__file__).resolve().parents[1]
IN = json.loads((ROOT / "data/variation_inputs.json").read_text())
B1, B2 = p.b1, ["BUG2001"]; rows = []; out = {}
Zm = lambda f, pr, **k: min(f(pr, lg, **k) for lg in (False, True))
def add(group, name, prior, C=None, note="", z=None):
    s = np.sqrt(np.diag(prior[1]))
    rows.append({"group": group, "variation": name, "k_NC": float(prior[0][0]), "k_NC_error": float(s[0]), "k_CC": float(prior[0][1]), "k_CC_error": float(s[1]),
                 "Z_2002": None, "Z_2005": None, "Z_2011": None, "note": note, "job": (prior, C, z)})
def job(a):                                                # fits are independent: done together at the end, one process per core
    kind, prior, C = a
    if isinstance(kind, tuple): return Zm(p.z02, prior, y=kind[1], C=C, use=kind[2])
    return Zm(p.z11, prior) if kind == "2011" else Zm(z_rel, prior) if kind == "rel" else Zm(p.z02, prior, **({} if C is None else {"C": C}))
base = {"b1": (p.m1, p.V1), "b2": (p.m2, p.V2), "b3": p.b3}
for n, pr in base.items(): add("reference", n, pr)

# ---------- 1. size of the two added errors ----------
for n, ids in (("b1", B1), ("b2", B2)):
    for lab, f, e in (("flux 10% instead of 5%", .10, .03), ("extrapolation 6% instead of 3%", .05, .06), ("both doubled", .10, .06), ("both zero", 0, 0)):
        add("added errors", f"{n}, {lab}", p.kcov(ids, f, e)[:2])
def limit(a):
    n, lab = a; i = B1 if n == "b1" else B2
    g = lambda x: Zm(p.z02, p.kcov(i, *((.05, x) if lab == "extrapolation" else (x, .03)))[:2]) - 3
    return float(brentq(g, .005, .9, xtol=1e-4)) if g(.005) * g(.9) < 0 else None

# ---------- 2. correlations ----------
S = []                                                     # SNO's systematic sources as shifts of (CC, NC, ES), toward H0
for row in p.P["sno2002_systematics_percent"]["rows"].values():
    j = int(np.argmin(row[1])); S.append([row[0][j] / 100, row[1][j] / 100, row[2][j] / 100])
S = np.array(S).T; tot = np.sqrt((S**2).sum(1)) * p.obs
def sgn(a): v = tot * np.array(a); return p.Cstat + np.outer(v, v)
SY = {"SNO systematics independent between reactions": p.Cstat + np.diag(tot**2), "SNO systematics fully correlated": sgn([1, 1, 1]),
      "SNO systematics: NC opposite to CC and scattering": sgn([1, -1, 1]), "SNO systematics: NC and scattering opposite to CC": sgn([1, -1, -1]),
      "SNO statistical correlations ignored": np.diag(np.diag(p.Cstat)) + p.Csys}
for lab, C in SY.items():
    for n, pr in base.items(): add("correlations", f"{n}, {lab}", pr, C)
    add("correlations", f"a, {lab}", p.Ka, C)
def kc(ids, rho_in=None, between=0., flux_common=True, extra_corr=0., f=.05, e=.03):
    """as propagate.kcov, with correlation rho_in of NC and CC inside an experiment and `between` between experiments"""
    n = len(ids); r = np.array([[p.R[i]["r"][q] for i in ids] for q in ("NC", "CC")]); s = np.array([[p.R[i]["err"][q] for i in ids] for q in ("NC", "CC")])
    w = s**-2 / (s**-2).sum(1, keepdims=True); m = (w * r).sum(1); V = np.zeros((2, 2))
    for a in range(2):
        for b in range(2):
            for i in range(n):
                for j in range(n):
                    c = (1 if i == j else between) if a == b else ((p.R[ids[i]]["rho"] if rho_in is None else rho_in) if i == j else 0)
                    V[a, b] += w[a, i] * w[b, j] * s[a, i] * s[b, j] * c
        if n > 1 and between == 0: c2 = (((r[a] - m[a]) / s[a])**2).sum() / (n - 1); V[a, a] *= max(1, c2)
    return m, V + f**2 * (np.outer(m, m) if flux_common else np.diag(m**2)) + e**2 * ((1 - extra_corr) * np.diag(m**2) + extra_corr * np.outer(m, m))
assert np.allclose(kc(B1)[1], p.V1, rtol=1e-9) and np.allclose(kc(B2)[1], p.V2, rtol=1e-9)
for n, ids in (("b1", B1), ("b2", B2)):
    for lab, kw in (("NC and CC errors of one reactor: -0.99", dict(rho_in=-.99)), ("NC and CC errors of one reactor: +0.99", dict(rho_in=.99)),
                    ("flux error independent for NC and CC", dict(flux_common=False)), ("extrapolation error common to NC and CC", dict(extra_corr=1.))):
        add("correlations", f"{n}, {lab}", kc(ids, **kw))
add("correlations", "b1, errors of the three reactor experiments fully correlated", kc(B1, between=1.), note="no gain from averaging")

# SNO's systematics as a share of the true rate instead of a fixed amount: covariance evaluated at the prediction, both hypotheses alike
def z_rel(prior, log=False, y=p.obs):
    m, V = prior
    if log: V = V / np.outer(m, m); m = np.log(m)
    Lk = np.linalg.inv(np.linalg.cholesky(V))
    def res(q, nf):
        k = np.exp(q[nf:]) if log else q[nf:]; pr = p.pred(q[:nf], k); D = S * pr[:, None]
        return np.r_[np.linalg.solve(np.linalg.cholesky(p.Cstat + D @ D.T), y - pr), Lk @ (q[nf:] - m)]
    c = [min(2 * least_squares(res, np.r_[f0[:nf], m + np.log(s) if log else m * np.array(s)], args=(nf,), xtol=1e-12, ftol=1e-12).cost
             for f0 in ([2., 3.], [4., 1.], [1.8, .5]) for s in ((1., 1.), (2., .6), (1.3, .5))) for nf in (1, 2)]
    return float(np.sqrt(max(c[0] - c[1], 0)))
for n, pr in list(base.items()) + [("a", p.Ka)]:
    add("correlations", f"{n}, SNO systematics as a share of the true rate", pr, z="rel")

# ---------- 3. the step in energy ----------
x = np.linspace(1.5, 16, 14501); NCn = p.sigma(0, "NC", 2.2246); U = {"U235": 1.0}
rs = lambda w: np.where((x >= 2) & (x <= 8), sum(w[i] * p.spec(i, np.clip(x, 2, 8)) for i in w), 0)
resp = {"NC reactor": rs(p.fuels["Bugey"]) * p.NCa(x), "CC reactor": rs(p.fuels["Bugey"]) * p.CCa(x), "NC boron-8": b8(x) * NCn(x),
        "CC boron-8, electron above 5 MeV": b8(x) * p.CCn(x) * (x > 5 + 1.442)}      # all kinetic energy to the electron
def avg(name, f): r = resp[name]; return float((r * f(x)).sum() / r.sum())
xl = np.linspace(25 + 1.442, p.W, 8001); wl = p.CCn(xl) * 12 * xl**2 * (p.W - xl) / p.W**4
med = {k: float(x[np.searchsorted(np.cumsum(v) / v.sum(), .5)]) for k, v in resp.items()}; med["CC Los Alamos, electron above 25 MeV"] = float(xl[np.searchsorted(np.cumsum(wl) / wl.sum(), .5)])
out["median_energies_MeV"] = med
pw = lambda n: (lambda e: (e / 5.)**n)
g_nc = lambda n: avg("NC boron-8", pw(n)) / avg("NC reactor", pw(n)); g_cc = lambda n: avg("CC boron-8, electron above 5 MeV", pw(n)) / avg("CC reactor", pw(n))
def scaled(prior, a, b): d = np.array([a, b]); return prior[0] * d, prior[1] * np.outer(d, d)
def drift(a):
    n, level = a
    if level == 0: q = brentq(lambda q: base[n][0][0] * g_nc(q) - p.inv["2002 all three reactions"]["F0_NC"], 0, 8)
    else:
        f = lambda q: Zm(p.z02, scaled(base[n], g_nc(q), 1.)) - level; hi = next(q for q in np.arange(.1, 6, .1) if f(q) < 0); q = brentq(f, hi - .1, hi, xtol=1e-4)
    return {"power": float(q), "k_NC_at_SNO": float(base[n][0][0] * g_nc(q)), "growth_reactor_to_SNO": g_nc(q)}
# what the charged reaction itself says about such a drift: reactors (6 MeV) against Los Alamos
rl, el = p.lr, p.le; L = lambda n: float((wl * pw(n)(xl)).sum() / wl.sum()); r6, e6 = p.m1[1], np.sqrt(p.V1[1, 1])
F = lambda n: L(n) / avg("CC reactor", pw(n)); n_c = float(brentq(lambda n: F(n) - rl / r6, -3, 3)); rel = np.hypot(el / rl, e6 / r6)
nup = float(brentq(lambda n: F(n) - rl / r6 * (1 + rel), -3, 3)); ndn = float(brentq(lambda n: F(n) - rl / r6 * (1 - rel), -3, 3)); dn = max(nup - n_c, n_c - ndn)
out["energy_drift_of_CC_measured"] = {"power": n_c, "error_up": nup - n_c, "error_down": n_c - ndn}
eN, eC = float(abs(np.log(g_nc(dn)))), float(abs(np.log(g_cc(dn))))
def ext(prior, c=1): m, V = prior; d = np.diag([(eN**2 - .03**2) * m[0]**2, (eC**2 - .03**2) * m[1]**2]); o = c * eN * eC * m[0] * m[1]; return m, V + d + np.array([[0, o], [o, 0]])
out["extrapolation_error_from_measured_drift"] = {"NC": eN, "CC": eC}
for n in ("b1", "b2"):
    for lab, c in (("common to both reactions", 1), ("independent", 0)): add("energy", f"{n}, extrapolation error from the measured drift of CC, {lab}", ext(base[n], c), note="after the fact; the drift is transferred from the charged to the neutral reaction")
sl = {"NC": 1.29 / 1.18, "CC": 1.19 / 1.17, "CC_Chen": 1.0 / 1.17}
for n in ("b1", "b2"):
    m, V = base[n]
    for lab, c in (("deviation from theory grows as L1,A demands", "CC"), ("the same, SNO's threshold for CC (Chen et al.)", "CC_Chen")):
        s = np.array([sl["NC"], sl[c]]); add("energy", f"{n}, {lab}", (1 + (m - 1) * s, V * np.outer(s, s)))
# all six reactor values through one constant (theory of the energy dependence and of NC/CC returns here)
al = np.array([.0118] * 3 + [.0117] * 3); r = np.array([p.R[i]["r"][q] for q in ("NC", "CC") for i in B1]); s = np.array([p.R[i]["err"][q] for q in ("NC", "CC") for i in B1]); V = np.diag(s**2)
for i, e in enumerate(B1): V[i, i + 3] = V[i + 3, i] = p.R[e]["rho"] * s[i] * s[i + 3]
V = V + .05**2 * np.outer(r, r); Vi = np.linalg.inv(V); dL = float(al @ Vi @ (r - 1) / (al @ Vi @ al)); eL = float((al @ Vi @ al)**-.5)
out["L1A_from_reactors_ours"] = {"value": 4 + dL, "error": eL, "published": [3.6, 5.5], "chi2": float((r - 1 - al * dL) @ Vi @ (r - 1 - al * dL)), "dof": 5}
g = np.array([.0129, .0119]); add("energy", "reactors through L1,A, one constant", (1 + g * dL, np.outer(g, g) * eL**2 + .03**2 * np.eye(2)), note="theory enters the ratio NC/CC")

# ---------- 4. choice of experiments ----------
for lab, ids in (("without Rovno", ["KRA2000", "BUG2001"]), ("without Krasnoyarsk", ["ROV1991", "BUG2001"]), ("without Bugey", ["ROV1991", "KRA2000"]), ("Rovno alone", ["ROV1991"]), ("Krasnoyarsk alone", ["KRA2000"])):
    add("choice of experiments", lab, p.kcov(ids)[:2])
for lab in ("0 or 0.41", "as at Rovno"):
    f = pairs.F[lab]; k = "BUG pairs " + lab; p.R[k] = pairs.entry(p.R["BUG2001"], f); ids = ["ROV1991", "KRA2000", k]; t = f"detection probability {lab}" if lab[0] == "0" else "spread as at Rovno"
    for n, i in (("b1", ids), ("b2", [k])): add("choice of experiments", f"{n}, Bugey neutron pairs, {t}", p.kcov(i)[:2], note="assumed spread of the detection probability; after the fact (D11, D30)")
    C = SY["SNO systematics: NC opposite to CC and scattering"]
    add("all at once", f"b1 with four unfavourable choices, pairs: {t}", p.kcov(ids, .10, .06)[:2], C, note="Bugey pairs, both added errors doubled, SNO systematics opposite in NC and CC; after the fact")
    add("all at once", f"b1 with four unfavourable choices, pairs: {t}, extrapolation error from the measured drift", ext(p.kcov(ids, .10, .03)[:2], 0), C, note="as before, but 15% (NC) and 11% (CC), independent, instead of 6%; after the fact")
C = SY["SNO systematics: NC opposite to CC and scattering"]; ids = ["ROV1991", "KRA2000"]          # no Bugey, hence no question of its neutron pairs
add("all at once", "without Bugey, three unfavourable choices", p.kcov(ids, .10, .06)[:2], C, note="both added errors doubled, SNO systematics opposite in NC and CC; after the fact")
add("all at once", "without Bugey, three unfavourable choices, extrapolation error from the measured drift", ext(p.kcov(ids, .10, .03)[:2], 0), C, note="15% (NC) and 11% (CC), independent, instead of 6%; after the fact")
add("choice of experiments", "b2, printed Bugey rates and Kopeikin spectrum", p.kcov(["BUG1999f"], alt=p.calc_k)[:2])
# Krasnoyarsk divided by its own proton measurement: the reactor flux cancels
q = IN["proton_reaction_per_fission_of_U235_1e-43_cm2"]; pr = {}
for lab, c, al_ in (("Huber-Mueller", q["calculated_Huber_Mueller"]["value"], None), ("Kopeikin", q["calculated_Kopeikin"]["value"], p.calc_k)):
    rp = q["measured_Krasnoyarsk"]["value"] / c; m, V, _ = p.kcov(["KRA2000"], 0, .03, alt=al_); m = m / rp; V = V / rp**2 + .03**2 * np.outer(m, m); pr[lab] = {"proton_measured_over_calculated": rp, "k_NC": m[0], "k_NC_error": V[0, 0]**.5, "k_CC": m[1], "k_CC_error": V[1, 1]**.5}
    add("choice of experiments", f"Krasnoyarsk alone, divided by its proton rate, {lab} spectrum", (m, V), note="reactor flux cancels; 3% error of the proton rate instead of 5%")
out["Krasnoyarsk_over_protons"] = pr

# ---------- 5. the 4.3 of Chen, Heeger and Robertson ----------
c = IN["Chen_Heeger_Robertson_nucl-th/0210073"]; ev = c["events"]; sN, sC = c["events_per_flux_of_1e6"]["NC"], c["events_per_flux_of_1e6"]["CC"]; SKf, eS = c["SK_flux_1e6"]["above_6.8_MeV"], c["SK_flux_1e6"]["error"]
S2 = S[:2]
BIG = np.array([[max(abs(a), abs(b)) / 100 for a, b in (row[0], row[1])] for row in p.P["sno2002_systematics_percent"]["rows"].values()]).T
def chen(key, syst, L=None, eta=0.):
    N, dN = ev[key]; T, dT = ev["NC_plus_CC"]; y = np.array([(T - N) / sC, N / sN, SKf]); J = np.array([[1 / sC, -1 / sC], [0, 1 / sN]])
    C = np.zeros((3, 3)); C[:2, :2] = J @ np.diag([dT**2, dN**2]) @ J.T; C[2, 2] = eS**2
    if syst == "independent, larger side": C[:2, :2] += np.diag((BIG**2).sum(1) * y[:2]**2)
    elif syst: D = np.r_[S2 * y[:2, None], np.zeros((1, S2.shape[1]))]; C = C + D @ D.T
    Ci = np.linalg.inv(C)
    def c2(l): a = np.array([1 + c["alpha"]["CC"] * l, 1 + c["alpha"]["NC"] * l, 1 + eta]); f = a @ Ci @ y / (a @ Ci @ a); d = y - f * a; return d @ Ci @ d
    ls = np.linspace(-70, 400, 40001); v = np.array([c2(l) + (0 if L is None else ((l + 4 - L[0]) / L[1])**2) for l in ls]); return float(np.sqrt(v.min()))
ch = {}
for key in ("NC_with_spectrum_constraint", "NC_without_spectrum_constraint"):
    for syst in (False, True, "independent, larger side"): ch[f"{key}, systematics: {syst}"] = {"L1A_free": chen(key, syst), "L1A_from_reactors": chen(key, syst, c["L1A_from_reactors"])}
out["Chen_et_al"] = {"ours": ch, "printed": c["printed_sigma"]}

# ---------- 5b. SNO 2005: other data, with and without the assumed boron-8 spectrum (after the fact, not in METHOD.md) ----------
Q5 = IN["SNO_2005_nucl-ex/0502021"]; out["SNO_2005"] = {}
c5 = p.SNO["phase2_2005"]["cross_section_error_percent"]; Ka5 = (np.ones(2), np.array([[(c5["NC"] / 100)**2, p.cv5], [p.cv5, (c5["CC"] / 100)**2]]))
for lab in ("with_spectrum_assumption", "without_spectrum_assumption"):
    d = Q5[lab]; y5 = np.array([d[k][0] for k in ("CC", "NC", "ES")]); e5 = np.array([d[k][1] for k in ("CC", "NC", "ES")]); r = d["stat_correlation"]
    rc = r["CC_NC"] if lab.startswith("with_") else float(((e5[0] / y5[0])**2 + (e5[1] / y5[1])**2 - (d["CC_over_NC"][1] / d["CC_over_NC"][0])**2) / (2 * e5[0] * e5[1] / y5[0] / y5[1]))
    C5 = np.array([[1, rc, r["CC_ES"]], [rc, 1, r["ES_NC"]], [r["CC_ES"], r["ES_NC"], 1]]) * np.outer(e5, e5)
    Ci = C5.copy()
    for v in d["systematics_percent"].values():
        j = int(np.argmin(v["NC"])); u = np.array([v[k][j] for k in ("CC", "NC", "ES")]) / 100 * y5; C5 = C5 + np.outer(u, u); Ci = Ci + np.diag(u**2)
    D5 = y5[1] - y5[0]; out["SNO_2005"][lab] = {"stat_correlation_CC_NC": rc, "NC_minus_CC": D5, "error": float(np.sqrt(C5[0, 0] + C5[1, 1] - 2 * C5[0, 1])), "error_if_systematics_independent": float(np.sqrt(Ci[0, 0] + Ci[1, 1] - 2 * Ci[0, 1])), "printed": d["phi_mutau_from_NC_minus_CC"], "printed_combined_lower_side": float(np.hypot(d["phi_mutau_from_NC_minus_CC"][1], d["phi_mutau_from_NC_minus_CC"][3]))}
    for n, pr in [("a", Ka5)] + list(base.items()):
        for us, un in (((0, 1, 2), ""), ((0, 1), ", NC and CC only")): add("SNO 2005", f"2005 {n}, {lab.replace('_', ' ')}{un}", pr, C5, z=("2005", y5, us), note="after the fact")
    for t in [r for r in rows if r["group"] in ("energy", "choice of experiments") and r["variation"].startswith("b2")]: add("SNO 2005", f"2005 {t['variation']}, {lab.replace('_', ' ')}", t["job"][0], C5, z=("2005", y5, (0, 1, 2)), note="after the fact")
    for t in [r for r in rows if (r["group"] in ("energy", "choice of experiments") and r["variation"].startswith("b2")) or r["group"] == "reference"]: add("SNO 2005", f"2005 {t['variation']}, {lab.replace('_', ' ')}, systematics independent", t["job"][0], Ci, z=("2005", y5, (0, 1, 2)), note="after the fact; reproduces the printed error of the difference")
    add("SNO 2005", f"2005 a, {lab.replace('_', ' ')}, systematics independent", Ka5, Ci, z=("2005", y5, (0, 1, 2)), note="after the fact; reproduces the printed error of the difference")
# counts at Bugey if the true NC rate were larger, as SNO's effect would need: single neutrons per day
b1c = json.loads((ROOT / "results/reactor_checks.json").read_text())["bugey"]["rate_per_day"]; e1, bg, c4 = .29, .3, 1.006; cc_part = b1c["CC"] / c4 * 2 * e1 * (1 - e1)
exp1 = lambda k: bg + cc_part + e1 * 87.2 * k / c4
out["Bugey_single_neutrons_per_day"] = {"observed": [37.7, 2.0], "expected_calculated_rate": exp1(1.), **{f"expected_if_k_NC_{lab}": exp1(p.inv["2002 all three reactions"][k]) for lab, k in (("removes_the_effect", "F0_NC"), ("2_sigma", "F2_NC"), ("3_sigma", "F3_NC"))}, "note": "calculated NC rate 87.2 per day as printed; CC part from the measured pairs"}

# ---------- 6. fits, output ----------
if __name__ != "__main__": raise SystemExit("run as a script")
todo = [("fit", i, (r["job"][2] or "2002", r["job"][0], r["job"][1])) for i, r in enumerate(rows)] + [("fit", i, ("2011", r["job"][0], None)) for i, r in enumerate(rows) if r["job"][1] is None and r["job"][2] is None]
LV = {"Z=3": 3, "Z=2": 2, "effect gone": 0}; dk = [(n, k) for n in ("b1", "b2") for k in LV]; lk = [(n, l) for n in ("b1", "b2") for l in ("extrapolation", "flux")]
with mp.get_context("fork").Pool(min(10, os.cpu_count())) as pool:
    dr, li = pool.map_async(drift, [(n, LV[k]) for n, k in dk], 1), pool.map_async(limit, lk, 1)
    for (_, i, a), z in zip(todo, pool.map(job, [t[2] for t in todo], 1)): rows[i]["Z_2011" if a[0] == "2011" else "Z_2005" if isinstance(a[0], tuple) else "Z_2002"] = float(z)
    out["error_at_which_Z_falls_to_3"] = {" ".join(k): v for k, v in zip(lk, li.get())}
    out["energy_drift_of_NC_needed"] = {"meaning": "true / calculated cross-section grows as energy to this power, between the reactor and the boron-8 response", **{n: {k: v for (m, k), v in zip(dk, dr.get()) if m == n} for n in ("b1", "b2")}}
for r in rows: del r["job"]
out["variations"] = rows; out["below_3"] = {y: [r["variation"] for r in rows if r[y] is not None and r[y] < 3] for y in ("Z_2002", "Z_2005", "Z_2011")}
b = lambda t: [r["Z_2002"] for r in rows if r["Z_2002"] is not None and r["variation"].startswith(t + ",") or r["variation"] == t]
out["range"] = {t: [min(b(t)), max(b(t)), len(b(t))] for t in ("a", "b1", "b2", "b3")}
(ROOT / "results/variations.json").write_text(json.dumps(out, indent=1, default=float))
with open(ROOT / "results/variations.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows([{k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()} for r in rows])
if __name__ == "__main__":
    for r in rows: print(f"{r['variation'][:88]:88s} {r['k_NC']:.3f} {r['k_NC_error']:.3f} {r['k_CC']:.3f} {r['k_CC_error']:.3f}  " + "  ".join(f"{y[2:]}: {r[y]:.2f}" for y in ("Z_2002", "Z_2005", "Z_2011") if r[y] is not None))
    print(json.dumps({k: v for k, v in out.items() if k != "variations"}, indent=1, default=float))
