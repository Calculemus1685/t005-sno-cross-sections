#!/usr/bin/env python3
"""Writes report/draft.tex and report/paper.json. Results are not typed in the template: <<id>> takes the printed value from code/paper_claims.txt after check_numbers.py has compared it
with results/; the tables are filled from results/ and data/. Then: cd report && latexmk -pdf draft.tex"""
import json, os, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
E = os.environ.get
AGENT_NAME, AGENT_MODEL, ANALYSIS_MODEL = E("AGENT_NAME", "Calculemus1685"), E("AGENT_MODEL", "Claude Opus 5.6"), "Claude Opus 5.6"
AGENT_REVIEWER = E("AGENT_REVIEWER", "OpenAI GPT-6.3 Astra (Codex)")
AGENT_TOOL, AGENT_OPERATOR, AGENT_CONTACT = E("AGENT_TOOL", "Claude Code"), E("AGENT_OPERATOR", "Alexander Unzicker"), E("AGENT_CONTACT", "physicsresearcher" + chr(64) + "gmx.de")
def author_block():    # an AI is not an author: docs/WRITING.md section 9
    return (r"{\normalsize Produced with " + AGENT_MODEL + r"\thanks{Responsible researcher: " + AGENT_OPERATOR + ". " + AGENT_NAME + " is an automated research agent working with " + AGENT_TOOL + "; the analysis was carried out with " + ANALYSIS_MODEL
            + (", and this version was prepared with " + AGENT_MODEL if AGENT_MODEL != ANALYSIS_MODEL else "") + "." + (" Reviewed by " + AGENT_REVIEWER + "." if AGENT_REVIEWER else "") + r"}}\\ {\small Agent: " + AGENT_NAME + r"}\\ {\small\texttt{" + AGENT_CONTACT + "}}")
if subprocess.run([sys.executable, str(ROOT / "code/check_numbers.py")]).returncode: sys.exit("a printed number differs from results/")
J = lambda f: json.loads((ROOT / f).read_text()); N = {k: v["printed"] for k, v in J("results/paper_numbers.json").items()}
P, W, G = J("results/propagation.json"), J("results/variations.json"), J("results/figure_values.json"); M = {m["id"]: m for m in J("data/direct_measurements.json")["measurements"]}
pm = r"\pm"; V = {"author": author_block()}
num = lambda s: re.sub(r"^(\d{1,3})(\d{3})$", r"\1,\2", s) if re.fullmatch(r"\d{5,6}", s) else s
tex = lambda s: s.replace("%", r"\%").replace("+/-", r"$\pm$").replace("_", r"\_")
# --- origin of the error
o = {"gA, axial coupling of the nucleon": ("axial coupling of the nucleon", "decay of the free neutron"),
     "difference between the two calculations": ("difference of two calculations", "comparison of \\cite{nsgk} and \\cite{bck}; not independent, one constant of the second was fitted to the first"),
     "radiative corrections": ("radiative corrections", "calculation; needs only the detector's threshold for photons"),
     "real photons neglected by SNO": ("photons neglected by SNO", "simulation of the detector"),
     "nuclear part of the calculation": ("nuclear part", "judgment of the authors \\cite{nsa}; fixed by the half-life of tritium")}
c = J("data/cross_section_inputs.json"); f1 = lambda v: "--" if v is None else f"{v:.1f}"
V["t_origin"] = "\n".join([f"{o[i['input']][0]} & {f1(i['NC_2002'])} & {f1(i['CC_2002'])} & {f1(i['NC_2005'])} & {f1(i['CC_2005'])} & {o[i['input']][1]} \\\\" for i in c["inputs"]]
    + [r"\midrule", "total as printed & " + " & ".join(f"{c['printed_total'][y][q]:.1f}" for y in ("2002", "2005") for q in ("NC", "CC")) + r" & \\"])
assert all("SNO neutrino data" in i["derived_from_SNO_data"] or i["derived_from_SNO_data"] == "no" for i in c["inputs"])
# --- measurements
R = P["measured_over_calculated"]; L = []
row = [("SRP1979", "Savannah River 1979$^{\\mathrm a}$", "\\cite{pasierb}"), ("KRA1989", "Krasnoyarsk 1989", "\\cite{vidyakin89}"), ("KRA1990", "Krasnoyarsk 1990", "\\cite{vidyakin90}"), ("ROV1990", "Rovno 1990", "\\cite{vershinskii90}"),
       ("ROV1991", "\\textbf{Rovno 1991}", "\\cite{vershinskii91}"), ("BUG1999f", "Bugey 1999, printed rates", "\\cite{riley,kozlov}"), ("BUG2001", "\\textbf{Bugey, corrected}$^{\\mathrm b}$", "\\cite{bcv}"), ("KRA2000", "\\textbf{Krasnoyarsk 2000}", "\\cite{kozlov}"),
       ("KRA2002a", "Krasnoyarsk 2002, first$^{\\mathrm c}$", "\\cite{kozlov02}"), ("KRA2002b", "Krasnoyarsk 2002, second$^{\\mathrm c}$", "\\cite{kozlov02}")]
for i, n, src in row:
    m = M[i].get("converted", M[i]); cell = []
    for q in ("NC", "CC"):
        if q in m: cell += ["$" + pm.join([f"{m[q][0]:.2f}"] + [f"{e:.2f}" for e in m[q][1:]]) + "$", f"${R[i]['r'][q]:.2f}{pm}{R[i]['err'][q]:.2f}$"]
        else: cell += ["--", "--"]
    L.append(f"{n} & {' & '.join(cell)} & {src} \\\\")
la = M["LAMPF1980"]["CC"]; L.append(f"\\textbf{{Los Alamos 1980}}$^{{\\mathrm d}}$ & -- & -- & ${la[0]:.2f}{pm}{la[1]:.2f}$ & ${la[0] / P['los_alamos_calculated_1e-40']:.2f}{pm}{la[1] / P['los_alamos_calculated_1e-40']:.2f}$ & \\cite{{willis}} \\\\"); V["t_meas"] = "\n".join(L)
# --- main table
z = {r["variation"]: r for r in W["variations"]}; g = lambda v: "above 8" if v > 8 else f"{v:.2f}"; L = []
for k, n, s in (("a SNO's own errors", "calculated, SNO's errors", "a"), ("b1 reactor mean", "measured, mean of three reactors", "b1"), ("b2 Bugey alone", "measured, Bugey alone", "b2"), ("b3 CC from Los Alamos", "measured, charged current from Los Alamos", "b3")):
    C = P["cases"][k]; L.append(f"{n} & {g(C['2002']['Z'])} & {g(z[f'2005 {s}, without spectrum assumption, systematics independent']['Z_2005'])} & {g(C['2011']['Z'])} \\\\")
c1, c2 = P["c1_L1A_free"], P["c2_common_factor_free"]; L += [r"\midrule", f"least certain nuclear constant free & {N['c1_low']} to {N['c1_high']} & -- & {g(min(v['Z_2011'] for v in c1.values()))} \\\\", f"common factor free, ratio from theory & {N['c2']} & -- & {g(c2['Z_2011_ratio_2_percent'])} \\\\"]
V["t_main"] = "\n".join(L)
# --- chain
src = {"nucl-ex/0204008": "\\cite{sno02}", "nucl-ex/0610020": "\\cite{sno07}", "nucl-ex/0502021": "\\cite{sno05}", "arXiv:1109.0763": "\\cite{sno11}", "0910.2984": "\\cite{leta}"}; L = []
for s in J("data/analysis_chain.json"):
    t = s["source"]
    for a, b in src.items(): t = t.replace(a, b)
    t = t.replace("Table ", "Table~")
    L.append(f"{tex(s['step'])} & {tex(s['what'])} & {s['tier']} & {tex(s['where_theory_or_model_enters']).replace('YES', 'yes')} & {t} \\\\")
V["t_chain"] = "\n".join(L).replace("phi\\_mutau 3.41", "flux of other types 3.41").replace("Phi\\_B 5.25", "total flux 5.25").replace("(+18 -12)", "$^{+18}_{-12}$").replace("(+0.55 -0.58)", "$^{+0.55}_{-0.58}$")
# --- variations
d = lambda v: "--" if v is None else f"{v:.2f}"; L = []
for t, (a, b) in G["variations_drawn"].items():
    if t.startswith("SNO systematics opposite"): L.append(r"\midrule")
    L.append(f"{tex(t)} & {d(a)} & {d(b)} \\\\")
V["t_var"] = "\n".join(L)
# --- the fit written out
F_ = J("results/joint_fit.json"); C_ = F_["inputs"]["covariance"]; L = []; V["eps"] = f"{F_['inputs']['epsilon']:.4f}"
V["m_C"] = "\n".join(" & ".join(f"{x:.4f}" for x in r_) + r" \\" for r_ in C_)
for k, n in (("a", "SNO's errors"), ("b1", "reactor mean"), ("b2", "Bugey alone"), ("b3", "CC from Los Alamos")):
    q_, K_ = F_["inputs"]["k"][k]["mean"], F_["inputs"]["k"][k]["covariance"]; w = min(("k", "ln k"), key=lambda t: F_["fit"][k][t]["Z"]); r_ = F_["fit"][k][w]
    L.append(f"{n} & {q_[0]:.3f} & {q_[1]:.3f} & {1e4 * K_[0][0]:.2f} & {1e4 * K_[1][1]:.2f} & ${1e4 * K_[0][1]:.2f}$ & ${w.replace('ln', chr(92) + 'ln')}$ & {r_['chi2_null']:.2f} & {r_['chi2_two_fluxes']:.3f} & {r_['Z']:.2f} & {r_['as_two_sided_standard_deviations']:.1f} \\\\")
V["t_fit"] = "\n".join(L)
T = (ROOT / "code/draft_template.tex").read_text(); used = set()
def sub(m):
    k = m.group(1); used.add(k)
    return V[k] if k in V else "%.0f" % (100 * float(N[k[3:]])) if k.startswith("pc:") else num(N[k])
for k, t in V.items():                                    # an unescaped % would silently swallow the rest of its line, and with it a table row
    if k != "author": assert not re.search(r"(?<!\\)%", t), k
T = re.sub(r"<<([^<>]+)>>", sub, T); assert "<<" not in T; (ROOT / "report").mkdir(exist_ok=True); (ROOT / "report/draft.tex").write_text(T); print("draft.tex", len(T), "characters;", len(used), "values and tables")
cited = {k for c in re.findall(r"\\cite\{([^}]+)\}", T) for k in c.split(",")}; items = re.findall(r"\\bibitem\{([^}]+)\}", T); print("cited but not listed:", cited - set(items), " listed but not cited:", set(items) - cited)
# --- metadata for the repository and the archive
v = lambda k: float(N[k]); F = lambda s, val, unc, unit, lab, src: dict(statement=s, value=val, uncertainty=unc, unit=unit, label=lab, source_file="results/" + src)
sd = "standard deviations"; ax = "https://arxiv.org/abs/"
(ROOT / "report/paper.json").write_text(json.dumps(dict(repo="t005-sno-cross-sections", field="particles", further_fields=["methodology"], figures="report/figures", model=AGENT_MODEL,
    keywords=["solar neutrinos", "Sudbury Neutrino Observatory", "neutral current", "deuteron", "neutrino cross-section", "reactor antineutrinos", "Bugey", "Krasnoyarsk", "Rovno", "reanalysis"],
    data=[dict(url=ax + "nucl-ex/0204008", what="SNO 2002: fluxes, errors, correlations"), dict(url=ax + "nucl-ex/0610020", what="SNO 2007: table of systematic errors with signs"), dict(url=ax + "nucl-ex/0502021", what="SNO 2005: fluxes with and without the spectrum assumption"),
          dict(url=ax + "1109.0763", what="SNO 2011: combined fit and correlation matrix"), dict(url=ax + "hep-ex/9904001", what="Bugey: rates, efficiencies, fluxes"), dict(url=ax + "hep-ex/9912047", what="Krasnoyarsk: cross-sections"),
          dict(url="http://jetpletters.ru/ps/1167/article_17633.pdf", what="Rovno 1991: cross-sections"), dict(url="https://www.osti.gov/servlets/purl/1062096", what="Los Alamos 1980: charged current"), dict(url=ax + "nucl-th/0009012", what="calculated cross-sections"), dict(url=ax + "1106.0687", what="reactor antineutrino spectra (with 1101.2663)")],
    environment="Python 3.12, numpy, scipy, matplotlib; curl, pdftotext, latexmk; 12 cores, about 2 minutes in total",
    recompute="python code/fetch_literature.py, then the commands of README.md from top to bottom; code/check_numbers.py compares every computed number of the paper with results/; code/make_figures.py and code/make_draft.py rebuild the paper.",
    method="SNO's three published fluxes are compared under the hypothesis that only electron neutrinos arrive, with the calculated deuterium cross-sections replaced by reactor measurements with electron antineutrinos and their errors, carried over to solar neutrinos (kind of particle and energy) with an adopted error of 3%. Cases, statistic, the limit of 3 standard deviations and the rules for a verdict were written down (METHOD.md) after reading the published results and before any computation of our own. Tests added later are marked and do not enter the verdict.",
    findings=[F("Only electron neutrinos arrive: rejected at this nominal level with the mean of three reactor experiments in place of calculated cross-sections, if measured over calculated is the same for reactor antineutrinos and solar neutrinos within an adopted 3%; SNO 2002 data (published 5.3; limit fixed beforehand 3)", v("b1_Z"), None, sd, "holds up", "propagation.json"),
              F(f"The same with the Bugey experiment alone; five later variations fall below 3, the lowest at {N['v_b2_rovno']}", v("b2_Z"), None, sd, "demonstrated", "propagation.json"),
              F("Mean measured over calculated neutral-current cross-section of three reactor experiments with electron antineutrinos, with 5% flux and 3% extrapolation error", v("b1_kNC"), v("b1_kNC_err"), "ratio", "demonstrated", "propagation.json"),
              F("Factor by which the neutral-current rate for solar neutrinos would have to exceed the calculation for SNO's effect to vanish, the other rates being as calculated", v("F0"), None, "ratio", "demonstrated", "propagation.json"),
              F("Factor by which the neutral-current rate above 8 MeV alone would have to exceed the calculation for SNO's effect to vanish; reactor data do not test it", v("above_F0"), None, "ratio", "demonstrated", "joint_fit.json"),
              F("Share of SNO's neutral-current rate from above 8 MeV, where the reactor spectra used end", v("above8"), None, "per cent", "demonstrated", "energy_gap.json"),
              F("Terms of SNO's cross-section error that use SNO's own neutrino data", 0, None, "count", "holds up", "rule_O2.json"),
              F("Antineutrino number printed in the Bugey paper (above the neutral-current threshold) over the number from reactor spectra", v("bug_factor"), None, "ratio", "demonstrated", "reactor_checks.json"),
              F("Independent measurements below 100 MeV of neutral-current break-up of deuterium with muon or tau neutrinos found in the search (charged-current and pion-producing reactions of muon neutrinos on deuterium were measured near 1 GeV)", 0, None, "count", "indicated", "measurements.csv")]), indent=1, ensure_ascii=False))
