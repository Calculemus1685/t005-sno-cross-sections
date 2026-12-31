#!/usr/bin/env python3
"""Recompute the reactor cross-sections from the counts and constants printed in the papers.

No theory of the deuteron reaction enters, except in the block marked 'folding'.
Input: numbers typed from the papers (page given). Output: results/reactor_checks.json
"""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
MEV = 1.602176634e-13  # J
out = {}

# ---------- independent antineutrino spectra per fission (per MeV) ----------
# U235, Pu239, Pu241: Huber 1106.0687 Table III; U238: Mueller et al. 1101.2663 Table VI. Fits valid 2 to 8 MeV.
COEF = {
    "U235": [4.367, -4.577, 2.100, -5.294e-1, 6.186e-2, -2.777e-3],
    "Pu239": [4.757, -5.392, 2.563, -6.596e-1, 7.820e-2, -3.536e-3],
    "Pu241": [2.990, -2.882, 1.278, -3.343e-1, 3.905e-2, -1.754e-3],
    "U238": [4.833e-1, 1.927e-1, -1.283e-1, -6.762e-3, 2.233e-3, -1.536e-4],
}
def spec(iso, e):
    return np.exp(sum(c * e**i for i, c in enumerate(COEF[iso])))

# ---------- Bugey: Riley et al., hep-ex/9904001 ----------
fis = {"U235": 4.17e24, "U238": 5.61e23, "Pu239": 2.10e24, "Pu241": 3.46e23}  # per day, Table 6 p. 17
Nf = sum(fis.values())
ND, R = 1.605e28, 1850.0                       # p. 17; Table 5 p. 16
geo = ND / (4 * np.pi * R**2)
e1 = 0.29; e2 = e1**2; e12 = 2 * e1 * (1 - e1)  # p. 14
n1, dn1, n2, dn2, corr4, bg = 37.7, 2.0, 2.45, 0.48, 1.006, 0.3   # pp. 15-16
def bugey(eps2):
    cc = n2 / eps2
    nc = (n1 - bg - cc * 2 * (e1 - eps2)) / e1
    return nc * corr4, cc * corr4
nc, cc = bugey(e2)
b = {"rate_per_day": {"NC": nc, "CC": cc, "printed": [88.1, 29.4]},
     "sigma_1e-44_per_fission": {"NC": nc / (geo * Nf) * 1e44, "CC": cc / (geo * Nf) * 1e44, "kozlov_table1": [3.29, 1.10]}}

T7 = np.array([[2.0,3.56e25],[2.25,2.99e25],[2.5,2.47e25],[2.75,2.09e25],[3.0,1.75e25],[3.25,1.45e25],[3.5,1.18e25],
 [3.75,9.47e24],[4.0,7.54e24],[4.25,5.93e24],[4.5,4.52e24],[4.75,3.44e24],[5.0,2.68e24],[5.25,2.07e24],[5.5,1.57e24],
 [5.75,1.21e24],[6.0,8.98e23],[6.25,6.49e23],[6.5,4.84e23],[6.75,3.55e23],[7.0,2.47e23],[7.25,1.58e23],[7.5,1.01e23],
 [7.75,6.13e22],[8.0,3.27e22]])                 # Table 7 p. 18, stops here at 8 MeV
S = lambda e: sum(fis[i] * spec(i, e) for i in fis)   # antineutrinos per MeV per day, independent spectra
b["table7_over_independent_spectrum"] = {f"{e:.2f}": float(n / S(e)) for e, n in T7 if e <= 7.5}
b["table7_antineutrinos_per_fission_2_to_8_MeV"] = float(T7[:, 1].sum() * 0.25 / Nf)   # all energies: 6.14, JETP Lett. 51, 94, p. 98
for name, eth, tab8, sig in (("NC", 2.23, 3.86e25, 6.08e-45), ("CC", 4.03, 8.01e24, 9.83e-45)):
    g = np.linspace(eth, 8, 4000)
    true = float(np.trapezoid(S(g), g)); rate = nc if name == "NC" else cc
    m = T7[:, 0] >= (2.25 if name == "NC" else 4.0)
    b[name + "_above_threshold"] = {
        "printed_antineutrinos_per_day": tab8, "sum_table7_times_0.25": float(T7[m, 1].sum() * 0.25),
        "independent_spectrum": true, "ratio_printed_to_independent": tab8 / true,
        "printed_per_fission": tab8 / Nf, "independent_per_fission": true / Nf,
        "sigma_from_printed_number": rate / (geo * tab8), "sigma_printed": sig,
        "sigma_from_independent_spectrum": rate / (geo * true),
        "per_fission_if_printed_sigma_x4_times_independent_flux_1e-44": 4 * sig * true / Nf * 1e44}

# folding: which spectrum reproduces the printed expected rates 87.2 and 30.4? BCK nucl-th/0008032 Tables I, II, L1A = 5.6
E_nc = np.arange(3, 11.); a = [.00312,.0282,.0865,.182,.318,.49,.710,.968]; bb = [.000036,.00034,.0011,.0024,.0043,.0069,.010,.014]
E_cc = np.arange(5, 11.); ac = [.0264,.110,.261,.482,.776,1.14]; bc = [.00030,.0014,.0034,.0065,.011,.016]
def interp(E, a, b_, eth, p):   # smooth in sigma/(E-Eth)^p
    y = (np.array(a) + 5.6 * np.array(b_)) * 1e-42 / (E - eth)**p
    f = PchipInterpolator(E, y, extrapolate=True)
    return lambda e: np.where(e > eth, f(np.maximum(e, E[0])) * np.clip(e - eth, 0, None)**p, 0)
sig_nc = interp(E_nc, a, bb, 2.2246, 2.0); sig_cc = interp(E_cc, ac, bc, 4.03, 2.0)
t7 = lambda e: np.exp(np.interp(e, T7[:, 0], np.log(T7[:, 1])))
fold = {}
for nm, s, eth, pr in (("NC", sig_nc, 2.2246, 87.2), ("CC", sig_cc, 4.03, 30.4)):
    g = np.linspace(eth, 8, 6000)
    fold[nm] = {"rate_with_table7": float(geo * np.trapezoid(s(g) * t7(g), g)),
                "rate_with_independent_spectrum": float(geo * np.trapezoid(s(g) * S(g), g)), "printed_expected": pr}
b["folding"] = fold

# two-neutron efficiency: mean of the square, not square of the mean; 0.41 at the centre, 0.29 on average (p. 14)
hi = e1 * 0.41
b["two_neutron_efficiency"] = {"used": e2, "upper_bound_if_0_to_0.41": hi,
    "rates_at_bound_NC_CC": bugey(hi), "change_at_bound_NC_CC": [bugey(hi)[0] / nc - 1, bugey(hi)[1] / cc - 1],
    "savannah_river_ratio_0.112_over_0.32^2_second_hand_1808.05516_p5": 0.112 / 0.32**2}
out["bugey"] = b

# ---------- Rovno: Vershinskii et al. 1991, JETP Lett. 53, 513 ----------
eps, eps12, eps2 = 0.330, 0.255, 0.236         # p. 515
N1, N2, bgR = 238., 51., 18.                   # pp. 515-516
Ncc = N2 / eps2; Nnc = (N1 - bgR - eps12 * Ncc) / eps
al = {"U235": .599, "Pu239": .281, "U238": .074, "Pu241": .046}
Ef = sum(al[i] * q for i, q in {"U235": 201.7, "U238": 205.0, "Pu239": 210.0, "Pu241": 212.4}.items())  # Riley Table 6
perN = Ef * MEV * 4 * np.pi * 1806.**2 / (1375e6 * 1e5 * 1.796e29) * 1e44
# one consistent reading: singles pass an amplitude cut of efficiency g, doubles do not; E = efficiency without cut
#   g*E = 0.330,  2 g (E - 0.236) = 0.255
g_ = (2 * eps - eps12) / (2 * eps2); E_ = eps / g_
r = {"N_CC": Ncc, "N_NC": Nnc, "printed": [216, 500], "sigma_1e-44": {"NC": Nnc * perN, "CC": Ncc * perN, "printed": [2.71, 1.17]},
     "sum_rule_mean_eps_from_doubles": eps12 / 2 + eps2, "printed_mean_eps": eps,
     "reading_amplitude_cut_on_singles_only": {"g": g_, "E": E_, "sd_of_E": (eps2 - E_**2)**.5, "mean_weighted": eps2 / E_},
     "1990_paper": {"eps_c_weighted_mean": 1 - 0.201 / 2 / 0.261, "eps2_before_amplitude_cut": 0.236, "cut_doubles": 0.427, "cut_singles": 0.683},
     "gain_singles_1991_over_1990": eps / 0.178, "gain_printed": 1.8,
     "doubles_1990_at_1375MW_without_cut": 17.3 / 0.427 * 1375 / 1195, "doubles_1991": N2,
     "doubles_1990_error": 6.7 / 0.427 * 1375 / 1195,
     "NC_if_eps_0.3635_instead": (N1 - bgR - eps12 * Ncc) / (eps12 / 2 + eps2) * perN}
out["rovno1991"] = r

# ---------- share of two-neutron events expected in each detector (theory-free: uses each paper's own result) ----------
out["R2_over_R1"] = {
    "bugey": {"counted": n2 / n1}, "rovno1991": {"counted": N2 / (N1 - bgR)},
    "bugey_efficiency_ratio": e2 / e1, "rovno_efficiency_ratio": eps2 / eps}
# ---------- SNO error budget 2002, nucl-ex/0204008 ref. 7, p. 5 ----------
q = lambda *x: float(np.sqrt(np.sum(np.square(x))))
out["sno_budget"] = {
    "2002_NC_quadrature": q(.6, .6, .1, 1.0), "2002_NC_printed": 1.3,
    "2002_CC_quadrature": q(.6, .6, .3, .7, 1.0), "2002_CC_printed": 1.8,
    "2002_CC_linear": .6 + .6 + .3 + .7 + 1.0,
    "2005_NC_quadrature": q(.5, 1.0, .1), "2005_NC_printed": 1.1, "2005_CC_quadrature": q(.5, 1.0, .3), "2005_CC_printed": 1.2}
if __name__ == "__main__":
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/reactor_checks.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))
