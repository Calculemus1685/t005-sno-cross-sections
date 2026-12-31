#!/usr/bin/env python3
"""Does "3 standard deviations" mean what it says when the cross-section errors are 9 to 20%? Simulated SNO and reactor data under "electron neutrinos only".
The statistic is that of propagate.py: the smaller of the values for k and ln k. Output: results/coverage.json (about 1 min on 10 cores)"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
import ctypes, json, multiprocessing as mp
try: L = ctypes.CDLL(None); L.mallopt(-3, 1 << 28); L.mallopt(-1, 1 << 30)       # Linux: keep freed memory instead of returning it for every small array
except (OSError, AttributeError): pass
from pathlib import Path
import numpy as np
from scipy.stats import norm
import propagate as p
ROOT = Path(__file__).resolve().parents[1]; W = np.linalg.inv(p.C02)
gN, gC = np.linspace(.2, 2.8, 110), np.linspace(.15, 2.5, 100); N, C = (g.ravel() for g in np.meshgrid(gN, gC, indexing="ij"))
one = np.ones_like(N); a = np.stack([C, N, one], 1); b = np.stack([0 * N, N, p.eps * one], 1)       # predictions per unit of phi_e, phi_mutau; order CC, NC, ES
quad = lambda v: np.stack([v[:, 0]**2, v[:, 1]**2, v[:, 2]**2, 2 * v[:, 0] * v[:, 1], 2 * v[:, 0] * v[:, 2], 2 * v[:, 1] * v[:, 2]])
CR = np.array([1, 1, 1, 2, 2, 2])                                                       # the factor 2 of the mixed terms counts once
d0 = (a @ W) / np.sqrt(np.einsum("gi,ij,gj->g", a, W, a))[:, None]; H0 = quad(d0)                  # chi2(H0) = y'Wy - (d0.y)^2
n = np.cross(a, b); d1 = n / np.sqrt(np.einsum("gi,ij,gj->g", n, p.C02, n))[:, None]; H1 = quad(d1)   # chi2(H1) = (d1.y)^2
kb, lb = (np.stack([u * u, 2 * u * v, v * v, u, v, one]) for u, v in ((N, C), (np.log(N), np.log(C))))
def coef(m, V): Q = np.linalg.inv(V); g = np.einsum("tij,tj->ti", Q, m); return np.stack([Q[:, 0, 0], Q[:, 0, 1], Q[:, 1, 1], -2 * g[:, 0], -2 * g[:, 1], np.einsum("ti,ti->t", m, g)], 1)
F, SUB = np.float32, 10; H0f, H1f, kbf, lbf = (v.astype(F) for v in (H0, H1, kb, lb))                       # single precision: twice as fast, Z changes by less than 0.001 (checked below)
def stat(y, m, Vabs, exact=False):
    if len(y) > SUB: r = [stat(y[i:i + SUB], m[i:i + SUB], Vabs, exact) for i in range(0, len(y), SUB)]; return np.concatenate([q[0] for q in r]), np.concatenate([q[1] for q in r])   # small pieces stay in the processor cache
    """y (t,3), m (t,2): Z (smaller version) and whether the best fit has phi_mutau > 0"""
    t_ = np.float64 if exact else F; h0, h1, k_, l_ = (H0, H1, kb, lb) if exact else (H0f, H1f, kbf, lbf)
    V = Vabs + .05**2 * np.einsum("ti,tj->tij", m, m) + .03**2 * np.einsum("ti,ij->tij", m**2, np.eye(2)); yq = (quad(y).T / CR).astype(t_)
    X0 = np.einsum("ti,ij,tj->t", y, W, y).astype(t_)[:, None] - yq @ h0; X1 = yq @ h1; Z = []; up = None
    good = (m > .02).all(1); ms = np.where(good[:, None], m, 1.)
    for B, cf in ((k_, coef(m, V)), (l_, coef(np.log(ms), V / np.einsum("ti,tj->tij", ms, ms)))):
        pr = cf.astype(t_) @ B; A1 = X1 + pr; j = A1.argmin(1); Z.append(np.sqrt(np.maximum((X0 + pr).min(1) - A1[np.arange(len(y)), j], 0)))
        if up is None: M = np.stack([a[j], b[j]], 2); f = np.linalg.solve(np.einsum("tia,ij,tjb->tab", M, W, M), np.einsum("tia,ij,tj->ta", M, W, y)[..., None])[..., 0]; up = f[:, 1] > 0
    return np.where(good, np.minimum(*Z), Z[0]), up
CASE = {"b1": p.b1, "b2": ["BUG2001"]}; PR = {c: p.kcov(i, 0, 0)[:2] for c, i in CASE.items()}
for c in CASE:
    z = float(stat(p.obs[None], PR[c][0][None], PR[c][1])[0][0]); f = p.cases["b1 reactor mean" if c == "b1" else "b2 Bugey alone"]["2002"]["Z"]; assert abs(z - f) < .03, (c, z, f)
def h0fit(c):                                               # most likely values of the unknown quantities if only electron neutrinos arrive
    m, V = PR[c]; V = V + .05**2 * np.outer(m, m) + .03**2 * np.diag(m**2); y = p.obs; X = y @ W @ y - (quad(y[None]).T[0] / CR) @ H0 + (coef(m[None], V[None]) @ kb)[0]; j = X.argmin()
    return np.array([N[j], C[j]]), float(a[j] @ W @ y / (a[j] @ W @ a[j]))
def run(t):
    c, k, phi, seed, size = t; g = np.random.default_rng(seed); k = np.array(k)
    y = g.multivariate_normal(phi * np.array([k[1], k[0], 1.]), p.C02, size); m = g.multivariate_normal(k, PR[c][1] + .05**2 * np.outer(k, k) + .03**2 * np.diag(k**2), size)
    z, up = stat(y, m, PR[c][1]); return [(int((z > q).sum()), int(((z > q) & up).sum())) for q in LEV]
g_ = np.random.default_rng(1); yt, mt = g_.multivariate_normal([1.6, 2.4, 2.1], p.C02, 300), g_.multivariate_normal(PR["b2"][0], PR["b2"][1], 300)
assert np.abs(stat(yt, mt, PR["b2"][1])[0] - stat(yt, mt, PR["b2"][1], True)[0])[stat(yt, mt, PR["b2"][1], True)[0] > .5].max() < 1e-3
LEV = [2., 3., 3.21, 3.5, 4.]
if __name__ == "__main__":
    jobs, key = [], []; B = 1000
    for c, tot in (("b2", 300_000), ("b1", 400_000)):
        kf, ph = h0fit(c); pts = {"most likely": (kf, ph), "calculated rates right": (np.ones(2), float(np.ones(3) @ W @ p.obs / W.sum())), "measured means right": (PR[c][0], None)}
        if c == "b1": pts.pop("measured means right")
        for nm, (k, f) in pts.items():
            if f is None: v = np.array([k[1], k[0], 1.]); f = float(v @ W @ p.obs / (v @ W @ v))
            for i in range(tot // B): jobs.append((c, tuple(k), f, [5, len(key)], B)); key.append((c, nm, tuple(map(float, k)), f))
    with mp.get_context("fork").Pool(min(10, os.cpu_count())) as pool: r = pool.map(run, jobs, 10)
    out = {}
    for q in dict.fromkeys(key):
        s = np.array([v for v, kk in zip(r, key) if kk == q]).sum(0); T = B * sum(kk == q for kk in key)
        out[f"{q[0]}, {q[1]}"] = {"k_NC": q[2][0], "k_CC": q[2][1], "phi_e": q[3], "simulated": T, "levels": {str(l): {"count_two_sided": int(s[i, 0]), "p_two_sided": s[i, 0] / T, "gaussian_two_sided": 2 * norm.sf(l),
            "count_excess": int(s[i, 1]), "p_excess": s[i, 1] / T, "gaussian_excess": norm.sf(l), "equivalent_sigma_excess": float(norm.isf(max(s[i, 1], 1) / T))} for i, l in enumerate(LEV)}}
    (ROOT / "results/coverage.json").write_text(json.dumps(out, indent=1, default=float))
    for k, v in out.items(): print(k, [round(v[x], 3) for x in ("k_NC", "k_CC", "phi_e")], v["simulated"], {l: (d["count_excess"], round(d["p_excess"] / d["gaussian_excess"], 2), round(d["equivalent_sigma_excess"], 2)) for l, d in v["levels"].items()})
