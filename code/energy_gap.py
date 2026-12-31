#!/usr/bin/env python3
"""At which neutrino energies were the reactions measured, and at which did SNO use them?

Response = spectrum x cross-section (nucl-th/0008032 Tables I, II, L1A = 5.6). Prints the 5, 50 and 95% points.
Needs literature/pdf/winter2006/paper.txt (fetch_literature.py). Output: results/energy_gap.json
"""
import json, re
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from check_reactor_papers import COEF, spec, fis
ROOT = Path(__file__).resolve().parents[1]
E = np.arange(3, 21.)
NC = {"nu": ([.00315,.0287,.0885,.188,.329,.514,.744,1.02,1.34,1.72,2.13,2.60,3.12,3.69,4.31,4.97,5.69,6.47],
             [.000035,.00034,.0011,.0024,.0044,.0070,.010,.015,.019,.025,.032,.039,.047,.056,.066,.077,.089,.102]),
      "anti": ([.00312,.0282,.0865,.182,.318,.49,.710,.968,1.27,1.61,1.99,2.41,2.87,3.37,3.91,4.49,5.11,5.76],
               [.000036,.00034,.0011,.0024,.0043,.0069,.010,.014,.019,.025,.031,.038,.046,.054,.064,.074,.085,.097])}
CCnu = ([.00344,.0439,.146,.320,.574,.914,1.34,1.87,2.48,3.20,4.01,4.93,5.95,7.08,8.31,9.66,11.12,12.70,14.39],
        [.000031,.00044,.0016,.0036,.0067,.011,.017,.024,.032,.042,.054,.067,.082,.098,.12,.14,.16,.18,.21])
CCan = ([.0264,.110,.261,.482,.776,1.14,1.58,2.09,2.68,3.33,4.06,4.85,5.71,6.63,7.63,8.68],
        [.00030,.0014,.0034,.0065,.011,.016,.023,.032,.041,.052,.065,.079,.094,.11,.13,.15])
def curve(e, a, th):
    f = PchipInterpolator(e, np.array(a) / (e - th)**2)
    return lambda x: np.where(x > th, f(np.clip(x, e[0], e[-1])) * np.clip(x - th, 0, None)**2, 0)
S = {"NC_nu": [curve(E, y, 2.2246) for y in NC["nu"]], "NC_anti": [curve(E, y, 2.2246) for y in NC["anti"]],
     "CC_nu": [curve(np.arange(2, 21.), y, 1.442) for y in CCnu], "CC_anti": [curve(np.arange(5, 21.), y, 4.03) for y in CCan]}
txt = (ROOT / "literature/pdf/winter2006/paper.txt").read_text().split("TABLE IV: The neutrino spectrum")[1]
pts = {}
for line in txt.splitlines():
    v = re.findall(r"-?\d+\.\d+", line)
    if len(v) == 15:
        for i in range(0, 15, 3): pts[float(v[i])] = float(v[i + 1])
assert len(pts) >= 150, len(pts)
eb = np.array(sorted(pts)); pb = np.array([pts[x] for x in eb])
b8 = lambda x: np.interp(x, eb, pb, left=0, right=0)
fuel = lambda w: (lambda x: np.where(x <= 8, sum(w[i] * spec(i, np.minimum(x, 8)) for i in w), 0))
cases = {"reactor NC, U235 (Krasnoyarsk)": (fuel({"U235": 1.}), "NC_anti"), "reactor NC, Bugey fuel": (fuel(fis), "NC_anti"),
         "reactor CC, U235 (Krasnoyarsk)": (fuel({"U235": 1.}), "CC_anti"), "reactor CC, Bugey fuel": (fuel(fis), "CC_anti"),
         "boron-8 NC, all energies (SNO)": (b8, "NC_nu"), "boron-8 CC, all energies": (b8, "CC_nu")}
x = np.linspace(1.5, 16, 14501); out = {}
for n, (sp, k) in cases.items():
    a, b = (f(x) for f in S[k]); r = sp(x) * (a + 5.6 * b); c = np.cumsum(r) / r.sum()
    out[n] = {"MeV_5_50_95": [round(float(x[np.searchsorted(c, q)]), 2) for q in (.05, .5, .95)],
              "percent_change_per_unit_L1A": round(100 * float((sp(x) * b).sum() / r.sum()), 2),
              "share_above_8MeV": round(float(r[x > 8].sum() / r.sum()), 3)}
out["neutrino_over_antineutrino_NC"] = {str(int(e)): round((NC["nu"][0][i] + 5.6 * NC["nu"][1][i]) / (NC["anti"][0][i] + 5.6 * NC["anti"][1][i]), 3)
                                        for i, e in enumerate(E) if e in (4, 5, 6, 8, 10, 12, 15)}
g2, dg2 = 3 * .50076**2 - .528**2 - .502**2, np.hypot(np.hypot(2 * .528 * .085, 2 * .502 * .017), 6 * .50076 * .00076)
out["tau_neutrino_coupling_if_nothing_else_is_invisible"] = {"g": g2**.5, "error": dg2 / 2 / g2**.5, "NC_rate_relative_to_expected": g2 / .25, "rate_error": dg2 / .25}
if __name__ == "__main__":
    (ROOT / "results/energy_gap.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))
