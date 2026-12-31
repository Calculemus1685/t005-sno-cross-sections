#!/usr/bin/env python3
"""Does SNO's difference between the reactions survive measured cross-section errors? Rules: METHOD.md sections 2-6.

Needs literature/pdf/nsgk2001/paper.pdf (fetch_literature.py) and pdftotext. Output: results/propagation.json, results/propagation.csv
"""
import csv, json, re, subprocess
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares, brentq
from check_reactor_papers import spec, fis

ROOT = Path(__file__).resolve().parents[1]
J = lambda n: json.loads((ROOT / "data" / n).read_text())
P, SNO = J("propagation_inputs.json"), J("sno_published.json")
MEAS = {m["id"]: m for m in J("direct_measurements.json")["measurements"]}
out, rows = {}, []

# ---------- 1. calculated cross-sections as SNO used them ----------
txt = subprocess.run(["pdftotext", "-layout", str(ROOT / "literature/pdf/nsgk2001/paper.pdf"), "-"], capture_output=True, text=True, check=True).stdout
tab = {}
for line in txt.splitlines():
    m = re.match(r"^\s*(\d+(?:\.\d)?)\s+" + r"\s+".join([r"(\d\.\d{3}) \(\s*(-?\d+)\)"] * 4) + r"\s*$", line)
    if m:
        g = m.groups(); tab[float(g[0])] = [float(g[1 + 2 * i]) * 10.0**int(g[2 + 2 * i]) for i in range(4)]
Eg = np.array(sorted(tab)); T = np.array([tab[e] for e in Eg])
assert len(Eg) > 120 and abs(T[Eg == 10.0][0, 1] - 1.047e-42) < 1e-46, len(Eg)
nr, rad = P["NSA2002_over_NSGK2001"], P["radiative_corrections_SNO"]
def sigma(col, kind, eth, corr=True):
    ok = T[:, col] > 0; f = PchipInterpolator(np.r_[eth, Eg[ok]], np.r_[0, np.sqrt(T[ok, col])])
    def s(e):
        v = np.where(e > eth, f(np.maximum(e, eth))**2, 0)
        if corr:
            v = v * np.interp(e, nr["E_MeV"], nr[kind])
            c = rad["CC"]; Ee = np.maximum(e - eth + .511, .511)
            v = v * (rad["NC"] if kind == "NC" else c[0] + c[1] * Ee + c[2] * Ee**2)
        return v
    return s
NCa, CCa, CCn = sigma(1, "NC", 2.2246), sigma(3, "CC", 4.03), sigma(2, "CC", 1.442)
NCa0, CCa0 = sigma(1, "NC", 2.2246, False), sigma(3, "CC", 4.03, False)
x = np.linspace(2, 8, 12001)
fuels = {"Krasnoyarsk": {"U235": 1.0}, "Rovno": MEAS["ROV1991"]["fuel"], "Bugey": {i: v / sum(fis.values()) for i, v in fis.items()}}
fold = lambda s, w: float(np.trapezoid(s(x) * sum(w[i] * spec(i, x) for i in w), x)) * 1e44
calc = {n: {"NC": fold(NCa, w), "CC": fold(CCa, w), "NC_no_corrections": fold(NCa0, w), "CC_no_corrections": fold(CCa0, w)} for n, w in fuels.items()}
# the same calculation with the U235 and U238 spectra of Kopeikin et al. 2103.01684 Table I (2 to 8 MeV)
kt = (ROOT / "literature/pdf/kopeikin2021/paper.txt").read_text().split("TABLE I. Reevaluated")[1]; kop = {}
for line in kt.splitlines():
    m = re.search(r"(?<![\d.])(\d\.\d{1,2})\s+(\d\.\d+)(?:×10−(\d))?(?:\s+[<∼]?\s*[\d.]+)?\s+(\d\.\d+)\s?(?:×10−(\d))?", line)
    if m and 2 <= float(m[1]) <= 8: kop.setdefault(float(m[1]), (float(m[2]) * 10.0**-int(m[3] or 0), float(m[4]) * 10.0**-int(m[5] or 0)))
ek = np.array(sorted(kop)); assert len(ek) == 25, ek
kspec = lambda i, e: np.exp(np.interp(e, ek, np.log([kop[q][0 if i == "U235" else 1] for q in ek]))) if i in ("U235", "U238") else spec(i, e)
foldk = lambda s, w: float(np.trapezoid(s(x) * sum(w[i] * kspec(i, x) for i in w), x)) * 1e44
calc_k = {n: {"NC": foldk(NCa, w), "CC": foldk(CCa, w)} for n, w in fuels.items()}
calc_0 = {n: {q: v[q + "_no_corrections"] for q in ("NC", "CC")} for n, v in calc.items()}
calc_k0 = {n: {"NC": foldk(NCa0, w), "CC": foldk(CCa0, w)} for n, w in fuels.items()}
xt = np.linspace(8, 10, 2001); tail = {q: float(np.trapezoid(s(xt) * spec("U235", xt), xt)) * 1e44 / calc["Krasnoyarsk"][q] for q, s in (("NC", NCa), ("CC", CCa))}
out["share_above_8_MeV_if_fit_extrapolated_U235"] = tail
gate_b = {}
for n, i in (("Krasnoyarsk", "KRA2000"), ("Rovno", "ROV1991")):
    for r in ("NC", "CC"): gate_b[f"{n} {r}"] = calc[n][r] / MEAS[i]["theory_quoted"][r][0]
# muon decay at rest, electron neutrinos: 12 E^2 (W - E) / W^4
W = 52.83; xm = np.linspace(1.5, W, 20001)
lampf_calc = float(np.trapezoid(CCn(xm) * 12 * xm**2 * (W - xm) / W**4, xm)) * 1e40
out["calculated_1e-44_cm2_per_fission"] = calc
out["gate_b_calculated_over_printed_theory"] = {**gate_b, "limit": 0.08, "passed": all(abs(v - 1) < .08 for v in gate_b.values()),
    "other_calculations_over_printed": {lab: {f"{n} {r}": c[n][r] / MEAS[i]["theory_quoted"][r][0] for n, i in (("Krasnoyarsk", "KRA2000"), ("Rovno", "ROV1991")) for r in ("NC", "CC")}
        for lab, c in (("no corrections", calc_0), ("Kopeikin spectrum", calc_k), ("Kopeikin spectrum, no corrections", calc_k0))}}
out["los_alamos_calculated_1e-40"] = lampf_calc

# ---------- 2. measured / calculated ----------
sub = P["one_neutron_subtraction"]
def entry(i, fuel, slope=None, rho=None):
    m = MEAS[i].get("converted", MEAS[i]); r, e, rel = {}, {}, {}
    for k in ("NC", "CC"):
        if k in m:
            v = m[k]; r[k] = v[0] / calc[fuel][k]; e[k] = float(np.hypot.reduce(v[1:])) / calc[fuel][k]
    if slope is not None:                       # share of the NC error that comes from the CC rate
        rho = max(-1, slope * MEAS[i]["CC"][1] / float(np.hypot.reduce(MEAS[i]["NC"][1:])))
    return {"r": r, "err": e, "rho": rho or 0.0}
k = sub["Krasnoyarsk"]; kr = -(k["NC_tank"][0] - k["NC_after_subtraction"][0]) * MEAS["KRA2000"]["CC"][1] / MEAS["KRA2000"]["CC"][0] / k["NC_after_subtraction"][1]
R = {"ROV1991": entry("ROV1991", "Rovno", sub["Rovno"]["value"]), "KRA2000": entry("KRA2000", "Krasnoyarsk", rho=kr),
     "BUG2001": entry("BUG2001", "Bugey", sub["Bugey"]["value"]), "BUG1999f": entry("BUG1999f", "Bugey", sub["Bugey"]["value"]),
     "KRA2002a": entry("KRA2002a", "Krasnoyarsk", rho=kr), "KRA2002b": entry("KRA2002b", "Krasnoyarsk", rho=kr),
     "SRP1979": entry("SRP1979", "Krasnoyarsk"), "KRA1989": entry("KRA1989", "Krasnoyarsk"), "KRA1990": entry("KRA1990", "Krasnoyarsk"), "ROV1990": entry("ROV1990", "Rovno")}
out["measured_over_calculated"] = R
FUEL = lambda i: "Rovno" if i[:3] == "ROV" else "Bugey" if i[:3] == "BUG" else "Krasnoyarsk"
def kcov(ids, flux=.05, extra=.03, rho_scale=1.0, alt=None):
    alt = alt or calc; sc = {q: np.array([calc[FUEL(i)][q] / alt[FUEL(i)][q] for i in ids]) for q in ("NC", "CC")}
    mean, err, w, chi, raw = {}, {}, {}, {}, {}
    for q in ("NC", "CC"):
        v = np.array([R[i]["r"][q] for i in ids]) * sc[q]; e = np.array([R[i]["err"][q] for i in ids]) * sc[q]; w[q] = e**-2 / np.sum(e**-2)
        mean[q] = float(w[q] @ v); c2 = float(np.sum(((v - mean[q]) / e)**2)); dof = max(len(ids) - 1, 1)
        chi[q] = c2; err[q] = float(np.sum(e**-2)**-.5) * max(1, (c2 / dof)**.5)
        raw[q] = err[q]
    cv = sum(w["NC"][j] * w["CC"][j] * R[i]["rho"] * R[i]["err"]["NC"] * R[i]["err"]["CC"] * sc["NC"][j] * sc["CC"][j] for j, i in enumerate(ids)) * rho_scale
    m = np.array([mean["NC"], mean["CC"]])
    C = np.array([[raw["NC"]**2, cv], [cv, raw["CC"]**2]]) + flux**2 * np.outer(m, m) + extra**2 * np.diag(m**2)
    return m, C, {"mean": mean, "err_of_mean": raw, "total_err": dict(zip(("NC", "CC"), np.sqrt(np.diag(C)).tolist())), "chi2": chi, "dof": len(ids) - 1, "correlation": float(C[0, 1] / np.sqrt(C[0, 0] * C[1, 1]))}

# ---------- 3. SNO 2002: data and covariance ----------
D, eps = SNO["phase1_2002"], P["ES_ratio_mutau_over_e"]["value"]
chan = ["CC", "NC", "ES"]; obs = np.array([D[c]["value"] for c in chan]); sc = D["stat_correlation"]
corr = np.array([[1, sc["CC_NC"], sc["CC_ES"]], [sc["CC_NC"], 1, sc["ES_NC"]], [sc["CC_ES"], sc["ES_NC"], 1]])
side = np.array([D["CC"]["stat"][0], D["NC"]["stat"][1], D["ES"]["stat"][1]]); Cstat = corr * np.outer(side, side)
Csys = np.zeros((3, 3))
for row in P["sno2002_systematics_percent"]["rows"].values():
    j = int(np.argmin(row[1]))                  # the shift that lowers NC, i.e. moves toward H0
    v = np.array([row[0][j], row[1][j], row[2][j]]) / 100 * obs; Csys += np.outer(v, v)
C02 = Cstat + Csys
A = np.array([[1, 0], [1, 1], [1, eps]])
def gls(C, use=(0, 1, 2)):
    u = list(use); Ci = np.linalg.inv(C[np.ix_(u, u)]); V = np.linalg.inv(A[u].T @ Ci @ A[u]); return V @ A[u].T @ Ci @ obs[u], V

def zfit(y, C, model, nflux, prior=None, log=False, use=None, fixed=None):
    """model(flux, k) -> prediction. prior = (mean, cov) of k or None; returns chi2 minimum over flux and k."""
    Li = np.linalg.inv(np.linalg.cholesky(C)); nk = 0 if prior is None else len(prior[0])
    if nk:
        m, V = prior
        if log: V = V / np.outer(m, m); m = np.log(m)
        Lk = np.linalg.inv(np.linalg.cholesky(V))
    if not nk:
        kk = np.ones(2) if fixed is None else fixed; z = np.zeros(nflux); p0 = model(z, kk)
        B = np.column_stack([model(np.eye(nflux)[i], kk) - p0 for i in range(nflux)])
        r = Li @ (y - p0); M = Li @ B; return float(np.sum((r - M @ np.linalg.lstsq(M, r, rcond=None)[0])**2))
    def res(p):
        f, q = p[:nflux], p[nflux:]
        kk = (np.exp(q) if log else q) if nk else (fixed if fixed is not None else np.ones(2))
        r = Li @ (y - model(f, kk)); return np.r_[r, Lk @ (q - m)] if nk else r
    best = np.inf
    for f0 in ([2., 3.], [4., 1.], [1.8, .5], [5., 0.]):
        for s in ((1., 1.), (2., .6), (1.3, .5)) if nk else ((1., 1.),):
            q0 = [] if not nk else (m + (np.log(s) if log else np.array(s) - 1)[:nk] if nk == 2 else m)
            best = min(best, 2 * least_squares(res, np.r_[f0[:nflux], q0], xtol=1e-12, ftol=1e-12, gtol=1e-12).cost)
    return best
pred = lambda f, k: np.array([k[1] * f[0], k[0] * (f[0] + (f[1] if len(f) > 1 else 0)), f[0] + eps * (f[1] if len(f) > 1 else 0)])
def z02(prior=None, log=False, use=(0, 1, 2), y=obs, C=C02, fixed=None, model=pred):
    u = list(use); mm = lambda f, k: model(f, k)[u]; c = C[np.ix_(u, u)]; yy = np.asarray(y)[u]
    a = zfit(yy, c, mm, 1, prior, log, fixed=fixed); b = zfit(yy, c, mm, 2, prior, log, fixed=fixed)
    return float(np.sqrt(max(a - b, 0)))

# ---------- 4. gate ----------
sh, rd = P["cross_section_error_shared_terms_percent2"]["value"], P["cross_section_error_shared_terms_percent2"]["radiative_NC_CC"]
ca = np.array([.013, .018]); cvs = (sum(t * t for t in sh) + rd[0] * rd[1]) / 1e4
Ka = (np.ones(2), np.array([[ca[0]**2, cvs], [cvs, ca[1]**2]]))
lin = lambda K: np.array([[K[1][1, 1] * obs[0]**2, K[1][0, 1] * obs[0] * obs[1], 0], [K[1][0, 1] * obs[0] * obs[1], K[1][0, 0] * obs[1]**2, 0], [0, 0, 0]])
fs, Vs = gls(Cstat); ff, Vf = gls(C02 + lin(Ka)); fx, Vx = gls(C02)
za = {"k": z02(Ka), "ln k": z02(Ka, True)}
ncl = P["sno2002_systematics_percent"]["rows"]; lo = [v[3][int(np.argmin(v[1]))] for v in ncl.values()]
hi = [v[3][1 - int(np.argmin(v[1]))] for v in ncl.values()]
gate = {"phi_e": fs[0], "phi_mutau": fs[1], "stat_error": Vs[1, 1]**.5, "stat_correlation": Vs[0, 1] / np.sqrt(Vs[0, 0] * Vs[1, 1]),
        "phi_mutau_with_full_covariance": ff[1], "total_error_full_covariance": Vf[1, 1]**.5, "Z_full_covariance": za,
        "Z_as_SNO_did_it": fs[1] / np.hypot(D["phi_mutau"]["stat"][1], D["phi_mutau"]["syst"][1]),
        "table_XXIV_phi_mutau_quadrature_percent": [float(np.hypot.reduce(lo)), float(np.hypot.reduce(hi))], "printed_percent": [13.2, 14.1],
        "cross_section_error_of_phi_mutau_percent_ours_NC_minus_CC": float(np.sqrt(lin(Ka)[1, 1] + lin(Ka)[0, 0] - 2 * lin(Ka)[0, 1]) / fs[1] * 100),
        "published": {"phi_mutau": 3.41, "stat": .45, "stat_correlation": -.678, "Z": 5.3, "cross_section_percent": 1.4}}
zmin = min(za.values())
gate["passed_phi"] = bool(abs(fs[1] - 3.41) <= .05); gate["passed_Z"] = bool(abs(zmin - 5.3) <= .3)
out["gate_a_2002"] = gate

# ---------- 5. SNO 2011 ----------
Q = SNO["combined_2011"]; ps = ["PhiB", "c0", "c1", "c2"]; y11 = np.array([Q[p]["value"] for p in ps])
def up(p, s): v = Q[p][s]; return max(v) if isinstance(v, list) else v
e11 = np.array([np.hypot(up(p, "stat"), up(p, "syst")) for p in ps]); C11 = np.array(Q["correlation"])[:4, :4] * np.outer(e11, e11)
m11 = lambda f, k: np.array([k[0] * f[0], k[1] / k[0], 0, 0])
def z11(prior=None, log=False, fixed=None): return float(np.sqrt(zfit(y11, C11, m11, 1, prior, log, fixed=fixed)))
c5 = SNO["phase2_2005"]["cross_section_error_percent"]; cv5 = (.5**2 + 1 + .1 * .3) / 1e4
Ka11 = (np.ones(2), np.array([[(c5["NC"] / 100)**2, cv5], [cv5, (c5["CC"] / 100)**2]]))

# ---------- 6. cases ----------
b1 = ["ROV1991", "KRA2000", "BUG2001"]; cases = {}
m1, V1, i1 = kcov(b1); m2, V2, i2 = kcov(["BUG2001"])
lr, le = .52 / lampf_calc, .18 / lampf_calc
b3 = (np.array([m1[0], lr]), np.diag([V1[0, 0], le**2 + (.03 * lr)**2]))
cen = lambda m, V: (np.ones(2), V / np.outer(m, m))
def add(name, prior, note="", extra=None):
    d = {"note": note, "k_mean_NC_CC": prior[0].tolist(), "k_err_NC_CC": np.sqrt(np.diag(prior[1])).tolist(), "k_correlation": float(prior[1][0, 1] / np.sqrt(prior[1][0, 0] * prior[1][1, 1]))}
    for lab, fn in (("2002", z02), ("2011", z11)):
        pr = Ka11 if (name.startswith("a") and lab == "2011") else prior
        zk, zl = fn(pr), fn(pr, True); d[lab] = {"Z_k": zk, "Z_lnk": zl, "Z": min(zk, zl)}
    if extra: d.update(extra)
    cases[name] = d
add("a SNO's own errors", Ka, "2002: 1.3% and 1.8%; 2011: 1.1% and 1.2% added by us (D7)")
add("b1 reactor mean", (m1, V1), "Rovno 1991, Krasnoyarsk 2000, Bugey after erratum", {"mean": i1})
add("b2 Bugey alone", (m2, V2), "after erratum, second hand", {"mean": i2})
add("b3 CC from Los Alamos", b3, "only neutrino measurement; not a condition")
m, V, i = kcov(["ROV1991", "KRA2000", "BUG1999f"]); add("b1 with Bugey 3.29, 1.10", (m, V), "traceable Bugey values, required variation (A9)", {"mean": i})
m, V, i = kcov(["BUG1999f"]); add("b2 with Bugey 3.29, 1.10", (m, V), "traceable Bugey values, required variation (A9)", {"mean": i})
add("b1 centred on 1", cen(m1, V1), "same relative errors"); add("b2 centred on 1", cen(m2, V2), "same relative errors")
for kid in ("KRA2002a", "KRA2002b"):
    m, V, i = kcov(["ROV1991", kid, "BUG2001"]); add(f"b1 with {kid}", (m, V), "abstract only", {"mean": i})
m, V, i = kcov(b1 + ["SRP1979"]); add("b1 with Savannah River", (m, V), "closed source, second hand", {"mean": i})
for nm, ids in (("b1", b1), ("b2", ["BUG2001"])):
    m, V, i = kcov(ids, rho_scale=0); add(f"{nm} NC and CC errors independent", (m, V), "ignores the common subtraction")
    for lab, al in (("calculation without SNO's corrections", calc_0), ("Kopeikin spectrum", calc_k)):
        m, V, i = kcov(ids, alt=al); add(f"{nm}, {lab}", (m, V), "after gate (b) failed for one of four values (D15)", {"mean": i})
out["cases"] = cases

# (c) theory free
def c1(aN, aC, y=obs, C=C02, comb=False):
    best = (np.inf, None)
    for L in np.r_[np.linspace(-1 / max(aN, aC) + .01, 100, 3000), np.geomspace(100, 1e5, 100)]:
        kk = np.array([1 + aN * L, 1 + aC * L])
        if comb: t = np.array([0, kk[1] / kk[0], 0, 0]); u = [1, 2, 3]; Ci = np.linalg.inv(C11[np.ix_(u, u)]); d = (y11 - t)[u]; c = d @ Ci @ d
        else:
            a = np.array([kk[1], kk[0], 1.]); Ci = np.linalg.inv(C); f = (a @ Ci @ y) / (a @ Ci @ a); d = y - f * a; c = d @ Ci @ d
        if c < best[0]: best = (float(c), float(L + 4))
    return best
def c1z(aN, aC):
    c, L = c1(aN, aC)
    def full(p): kk = np.array([1 + aN * p[2], 1 + aC * p[2]]); return np.linalg.inv(np.linalg.cholesky(C02)) @ (obs - pred(p[:2], kk))
    lo_ = -1 / max(aN, aC) + .01; f = min(2 * least_squares(full, [1.8, 3, s], bounds=([-20, -20, lo_], [50, 50, 1e5])).cost for s in (-30, 0, 30, 200))
    return {"Z_2002": float(np.sqrt(max(c - f, 0))), "L1A_at_minimum_H0": L, "chi2_H0": c, "chi2_free": f}
out["c1_L1A_free"] = {"alpha_ours_true_cross_sections_1.29_1.19": {**c1z(.0129, .0119), "Z_2011": c1(.0129, .0119, comb=True)[0]**.5},
                      "alpha_Chen_et_al_1.3_1.0": {**c1z(.013, .010), "Z_2011": c1(.013, .010, comb=True)[0]**.5}}
c2 = {}
for lab, lg in (("k", False), ("ln k", True)):
    big = 1e3; mm = lambda f, k: pred(f, np.array([k[0] * k[1], k[0]]))
    # k[0] common factor, no information (error 1000); k[1] = NC/CC ratio, 2%
    def r(p, H0, lg=lg):
        kc = np.exp(p[0]); rr = np.exp(p[1]) if lg else p[1]; f = [p[2]] if H0 else [p[2], p[3]]
        return np.r_[np.linalg.inv(np.linalg.cholesky(C02)) @ (obs - pred(f, np.array([kc * rr, kc]))), ((p[1] if lg else p[1] - 1) / .02)]
    s1 = 0. if lg else 1.
    h = min(2 * least_squares(r, [a, s1, b], args=(True,)).cost for a in (-1, 0, .5) for b in (1.8, 3)); f_ = min(2 * least_squares(r, [a, s1, b, 3.], args=(False,)).cost for a in (-1, 0, .5) for b in (1.8, 3))
    c2[lab] = float(np.sqrt(max(h - f_, 0)))
s11 = np.array([[e11[1]**2 + .02**2]]); out["c2_common_factor_free"] = {"Z_2002": c2, "Z_2011_ratio_2_percent": float(min(z11((np.ones(2), np.array([[10.0004, 10.], [10., 10.]])), True), 99))}
out["c3_both_free"] = {"NC_CC_comparison": "no information by construction", "remaining": "electron scattering, section 5 of METHOD.md"}

# ---------- 7. inverted question ----------
def cross(fn, z, lo, hi):
    g = np.geomspace(lo, hi, 400); v = np.array([fn(q) for q in g]) - z
    i = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0]
    return None if len(i) == 0 else float(brentq(lambda q: fn(q) - z, g[i[0]], g[i[0] + 1]))
def zero(use):
    f = lambda q: gls_k(q, use); return float(brentq(f, 1, 20))
def gls_k(q, use=(0, 1, 2)):
    u = list(use); B = A.copy().astype(float); B[1] *= q; Ci = np.linalg.inv(C02[np.ix_(u, u)]); V = np.linalg.inv(B[u].T @ Ci @ B[u]); return (V @ B[u].T @ Ci @ obs[u])[1]
inv = {}
for lab, use in (("2002 all three reactions", (0, 1, 2)), ("2002 NC and CC only", (0, 1))):
    fn = lambda q, u=use: z02(fixed=np.array([q, 1.]), use=u); fc = lambda q, u=use: z02(fixed=np.array([1., q]), use=u)
    g = np.geomspace(1, 20, 300); vals = [fn(q) for q in g]; gc = np.geomspace(.05, 1, 300); vc = [fc(q) for q in gc]
    inv[lab] = {"F0_NC": zero(use), "F3_NC": cross(fn, 3, 1, 20), "F2_NC": cross(fn, 2, 1, 20), "min_Z_over_k_NC": min(vals), "k_NC_at_min": float(g[int(np.argmin(vals))]),
                "F3_CC": None if min(vc) > 3 else float(1 / cross(lambda q: fc(1 / q), 3, 1, 20)), "F2_CC": None if min(vc) > 2 else float(1 / cross(lambda q: fc(1 / q), 2, 1, 20)), "min_Z_over_k_CC": min(vc)}
inv["2002 plain ratio NC/CC"] = obs[1] / obs[0]
fn = lambda q: z11(fixed=np.array([q, 1.]))
inv["2011"] = {"F0_NC": 1 / y11[1], "F3_NC": cross(fn, 3, 1, 20), "F2_NC": cross(fn, 2, 1, 20), "min_Z": min(fn(q) for q in np.geomspace(2, 5, 300))}
out["inverted"] = inv
up95 = {i: R[i]["r"]["NC"] + 1.96 * R[i]["err"]["NC"] for i in R if "NC" in R[i]["r"]}
out["NC_upper_95_percent_of_each_measurement"] = up95

# ---------- 8. without the deuterium cross-sections ----------
sk = P["superkamiokande"]; s5 = {}
for nm, v, st, sy in (("SNO 2002", 2.39, .24, .12), ("SK 2001", 2.32, .03, .08), ("SK 2024", 2.336, .011, .043)):
    for mn, mo in P["solar_models"].items():
        dn = mo["err"][1]; s5[f"{nm} against {mn}"] = {"ratio": v / mo["value"], "Z": (mo["value"] - v) / np.hypot(dn, np.hypot(st, sy))}
out["electron_scattering_against_solar_models"] = s5
# after the fact, not in METHOD.md: reactions compared in pairs with measured k
yS = np.r_[obs, 2.32]; CS = np.zeros((4, 4)); CS[:3, :3] = C02; CS[3, 3] = .03**2 + .08**2
pS = lambda f, k: np.r_[pred(f, k), f[0] + eps * (f[1] if len(f) > 1 else 0)]
pairs = {}
for lab, use in (("SNO CC, NC, ES and SK", (0, 1, 2, 3)), ("NC and SK, no CC", (1, 3)), ("CC and SK, no NC", (0, 3)), ("NC and SNO ES, no CC", (1, 2)), ("CC and SNO ES, no NC", (0, 2)), ("CC and NC", (0, 1))):
    pairs[lab] = {}
    for cn, pr in (("a", Ka), ("b1", (m1, V1)), ("b2", (m2, V2)), ("b3", b3)):
        pairs[lab][cn] = min(z02(pr, lg, use, yS, CS, model=pS) for lg in (False, True))
out["post_hoc_pairs_with_SK2001"] = pairs

def chr_(use, aN, aC, dL=4.6, L0=3.6):         # L1,A from reactors, nucl-th/0210073 Table II; they print 5.1 (SNO) and 5.3 (with SK)
    m = np.array([1 + aN * (L0 - 4), 1 + aC * (L0 - 4)]); g = np.array([aN, aC]) * dL
    return z02((m, np.outer(g, g) + 1e-8 * np.eye(2)), False, use, yS, CS, model=pS)
out["check_against_Chen_et_al"] = {"SNO only": chr_((0, 1, 2), .013, .010), "SNO and SK": chr_((0, 1, 2, 3), .013, .010), "printed": [5.1, 5.3]}
yc = np.r_[y11, 2.32]; Cc = np.zeros((5, 5)); Cc[:4, :4] = C11; Cc[4, 4] = CS[3, 3]
mc = lambda f, k: np.array([k[0] * f[0], k[1] / k[0] * (f[1] if len(f) > 1 else 1), 0, 0, f[0] * ((f[1] + eps * (1 - f[1])) if len(f) > 1 else 1)])
out["post_hoc_2011_with_SK2001"] = {cn: min(float(np.sqrt(max(zfit(yc, Cc, mc, 1, pr, lg) - zfit(yc, Cc, mc, 2, pr, lg), 0))) for lg in (False, True)) for cn, pr in (("a", Ka11), ("b1", (m1, V1)), ("b2", (m2, V2)), ("b3", b3))}

# ---------- 9. verdict ----------
Z = lambda n: cases[n]["2002"]["Z"]; F2 = inv["2002 all three reactions"]["F2_NC"]; F2n = inv["2002 NC and CC only"]["F2_NC"]
need = i1["mean"]["NC"] + 3 * i1["total_err"]["NC"]; mx = max(up95.values()); o2 = json.loads((ROOT / "results/rule_O2.json").read_text())
ok2 = lambda f: f is None or (f >= need and f > mx)
out["verdict"] = {"S1": bool(Z("b1 reactor mean") >= 3 and Z("b2 Bugey alone") >= 3), "Z_b1": Z("b1 reactor mean"), "Z_b2": Z("b2 Bugey alone"),
                  "S2_with_F2_all_three": bool(ok2(F2)), "S2_with_F2_NC_CC_only": bool(ok2(F2n)), "F2_all_three": F2, "F2_NC_CC_only": F2n, "b1_mean_plus_3_errors": need, "largest_single_95_limit": mx,
                  "O1": bool(Z("b1 reactor mean") < 3), "O2_input": o2}
(ROOT / "results/propagation.json").write_text(json.dumps(out, indent=1, default=float))
with open(ROOT / "results/propagation.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["case", "k_NC", "k_NC_error", "k_CC", "k_CC_error", "k_correlation", "Z_2002_linear", "Z_2002_log", "Z_2011_linear", "Z_2011_log", "note"])
    for n, d in cases.items():
        w.writerow([n] + [f"{v:.3f}" for v in (d["k_mean_NC_CC"][0], d["k_err_NC_CC"][0], d["k_mean_NC_CC"][1], d["k_err_NC_CC"][1], d["k_correlation"], d["2002"]["Z_k"], d["2002"]["Z_lnk"], d["2011"]["Z_k"], d["2011"]["Z_lnk"])] + [d["note"]])
if __name__ == "__main__":
    print(json.dumps(out, indent=1, default=float))
