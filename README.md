# T005: were the reaction rates behind the SNO result ever measured independently?

- `code/fetch_literature.py`, `code/sources.csv`: download the open sources, log them in `data/download_log.json`.
- `data/direct_measurements.json`: every direct measurement of neutrino break-up of deuterium found, with source and what was read.
- `data/sno_published.json`: SNO's published fluxes, errors and correlations.
- `METHOD.md`: rules fixed before the analysis. `OBJECTIONS.md`: the strongest objections from both sides, with answers. `ASSUMPTIONS.md`, `DISCREPANCIES.md`: decisions and deviations.

    python code/fetch_literature.py        # needs curl and pdftotext
    python code/check_reactor_papers.py   # reactor cross-sections recomputed from printed counts -> results/reactor_checks.json
    python code/energy_gap.py             # energies measured against energies used -> results/energy_gap.json
    python code/build_tables.py           # tables -> results/*.csv, results/rule_O2.json
    python code/propagate.py              # SNO with its own, measured and free cross-sections; verdicts -> results/propagation.json, .csv (10 s)
    python code/check_propagation.py      # the same significances from a grid; margin of the single-experiment case (15 s)
    python code/vary.py                   # self-examination: about 110 variations of correlations, errors, energy step, data -> results/variations.json, .csv (20 s, 10 processes)
    python code/joint_fit.py              # the fit written out, goodness of fit, a deviation above 8 MeV, neutron pairs at Bugey (code/pairs.py) -> results/joint_fit.json (20 s)
    python code/coverage.py               # simulated data: does "3 standard deviations" mean it? -> results/coverage.json (55 s, 10 processes)
    python code/check_calculation.py      # the calculated cross-sections against two calculations made after the 2006 erratum -> results/calculation_check.json (10 s)
    python code/make_figures.py           # the three figures -> report/figures/, results/figure_values.json (10 s)
    python code/check_sources.py          # are the transcribed numbers in the papers? code/source_quotes.txt -> results/source_check.json (15 s, needs the downloaded papers)
    python code/check_numbers.py          # every number of the paper against results/: code/paper_claims.txt -> results/paper_numbers.json (after make_figures.py)
    python code/make_draft.py             # code/draft_template.tex filled from results/ -> report/draft.tex, report/paper.json; then: cd report && latexmk -pdf draft.tex

- `data/cross_section_inputs.json`: every term of the cross-section error SNO quoted, with its origin.
- `data/analysis_chain.json`: from light to neutrino types, ten steps, with source and page.
- `data/neutral_current_universality.json`: tests outside SNO that the neutral current is the same for all neutrino types.
- `data/propagation_inputs.json`: SNO's table of systematic errors, corrections, Super-Kamiokande and solar-model fluxes, with source.
- `data/variation_inputs.json`: SNO 2005 fluxes and errors, the event table of Chen, Heeger and Robertson, the reaction on protons, with source.
- `data/deuterium_above_100_MeV.json`: muon neutrinos on deuterium at higher energies, outside the survey of the paper; examples from abstracts.
