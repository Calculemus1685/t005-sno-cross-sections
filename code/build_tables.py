#!/usr/bin/env python3
"""Write the published tables (CSV) from data/*.json: measurements, analysis chain, inputs to the cross-section error."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
J = lambda n: json.loads((ROOT / "data" / n).read_text())
def write(name, head, rows):
    with (ROOT / "results" / name).open("w", newline="") as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)
    print(name, len(rows), "rows")
def pm(v): return "" if not v else " +/- ".join(str(x) for x in v)
(ROOT / "results").mkdir(exist_ok=True)
write("measurements.csv", ["id", "experiment", "particle", "energy", "reactions", "NC", "CC", "unit", "theory_printed_NC", "theory_printed_CC",
      "where_theory_enters", "source_and_page", "what_was_read", "open_access", "use", "warning"],
      [[m["id"], m["experiment"], m.get("particle", "antineutrino_e"), m.get("energy", "reactor"), m["reaction"], pm(m.get("NC")), pm(m.get("CC")), m["unit"],
        pm(m.get("theory_quoted", {}).get("NC")), str(m.get("theory_quoted", {}).get("CC", "")).strip("[]").replace(", ", " +/- "),
        m["theory_enters"], m["source_pages"], m["read"], m["open_access"], m["use"], m.get("warning", "")] for m in J("direct_measurements.json")["measurements"]])
c = J("analysis_chain.json"); write("analysis_chain.csv", list(c[0]), [list(r.values()) for r in c])
i = J("cross_section_inputs.json"); r = i["inputs"]
write("cross_section_error_inputs.csv", [k + ("_percent" if k[-4:] in ("2002", "2005") else "") for k in r[0]], [["not listed" if v is None else v for v in x.values()] for x in r])
write("L1A_values.csv", list(i["values_of_L1A"][0]), [list(x.values()) for x in i["values_of_L1A"]])
# rule O2 of METHOD section 6: how much larger is the error once inputs derived from SNO data are removed?
q = lambda k: sum(x[k]**2 for x in r if x[k] is not None)**.5
bad = [x["input"] for x in r + i["other_inputs_of_the_calculation"] if x["derived_from_SNO_data"].lower().startswith("yes")]
o2 = {"inputs_derived_from_SNO_neutrino_data": bad, "error_growth_factor": 1.0 if not bad else None, "limit_for_O2": 2,
      "quadrature_percent": {k: round(q(k), 2) for k in ("NC_2002", "CC_2002", "NC_2005", "CC_2005")}, "printed_percent": i["printed_total"]}
(ROOT / "results/rule_O2.json").write_text(json.dumps(o2, indent=1)); print(json.dumps(o2))
