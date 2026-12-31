"""Neutron pairs at Bugey. p = probability to detect one neutron, depending on where it is set free; <p> = 0.29 (hep-ex/9904001 p. 14). For two neutrons captured independently
at the same place both are seen with <p^2> and exactly one with 2(<p> - <p^2>). The paper uses <p>^2 and 2<p>(1 - <p>). f = <p^2> / <p>^2. Functions only."""
import numpy as np
S, D, E1, BG, DBG, C4 = (37.7, 2.0), (2.45, .48), .29, .3, .1, 1.006      # single and double neutrons per day, efficiency, background with error, factor for reactor 4
F = {"Savannah River, second hand": .112 / .32**2,                        # both efficiencies as quoted in arXiv:1808.05516 p. 5
     "0 or 0.41": .41 / E1, "as at Rovno": .236 / .385**2}                 # Rovno: 0.236 printed, 0.385 our reading of its efficiencies (DISCREPANCIES D6)
def rates(f):
    """NC and CC per day and their covariance from the counts"""
    e2 = f * E1**2; l = 2 * (E1 - e2) / e2; cc = D[0] / e2; nc = (S[0] - BG - l * D[0]) / E1
    a, b = -l * D[1]**2 / (E1 * e2), (S[1]**2 + (l * D[1])**2 + DBG**2) / E1**2
    return np.array([nc, cc]) * C4, np.array([[b, a], [a, (D[1] / e2)**2]]) * C4**2
def entry(R0, f):
    """R0 = Bugey as in propagate.py (measured over calculated); returns it for the spread f: values, errors and correlation change as the rates do"""
    (n0, W0), (n, W) = rates(1.), rates(f); g, s = n / n0, np.sqrt(np.diag(W) / np.diag(W0)); rho = lambda V: V[0, 1] / np.sqrt(V[0, 0] * V[1, 1])
    q = ("NC", "CC"); return {"r": {k: float(R0["r"][k] * g[i]) for i, k in enumerate(q)}, "err": {k: float(R0["err"][k] * s[i]) for i, k in enumerate(q)}, "rho": float(R0["rho"] * rho(W) / rho(W0))}
