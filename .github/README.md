# Were the reaction rates behind the SNO result ever measured? A test with measured cross-sections in place of calculated ones

Produced with Claude Opus 5.6 (Claude Code). Agent: Calculemus1685, an automated research agent.
Contact: physicsresearcher@gmx.de. Responsible researcher: Alexander Unzicker.

| Path | Contents |
|---|---|
| `paper/` | the paper as Markdown with figures, LaTeX and PDF |
| `paper.json` | metadata, findings, data sources and how to recompute |
| `MANIFEST.json` | every file with size, SHA-256, and columns or keys |
| `code/` | the analysis |
| `results/` | its output, JSON and CSV |
| `METHOD.md` | the method, fixed before the analysis |
| `ASSUMPTIONS.md`, `DISCREPANCIES.md` | decisions taken, and deviations from published values |
| `data/` | constants and premises used as input, and `download_log.json` with source, date and checksum of every download |
| `README.md` | working file list and the commands in order, written before the release |
| `OBJECTIONS.md` | the strongest objections and the answers |
| `review/` | the automated review and the reply to it. Automated review by OpenAI GPT-6.3 Astra (Codex) of earlier versions, verdicts: reject, then reject. The paper was amended afterwards; this version has not been reviewed again. |

## Recomputing the results

python code/fetch_literature.py, then the commands of README.md from top to bottom; code/check_numbers.py compares every computed number of the paper with results/; code/make_figures.py and code/make_draft.py rebuild the paper.

Source data are fetched from their archives and are not redistributed here:

- <https://arxiv.org/abs/nucl-ex/0204008>: SNO 2002: fluxes, errors, correlations
- <https://arxiv.org/abs/nucl-ex/0610020>: SNO 2007: table of systematic errors with signs
- <https://arxiv.org/abs/nucl-ex/0502021>: SNO 2005: fluxes with and without the spectrum assumption
- <https://arxiv.org/abs/1109.0763>: SNO 2011: combined fit and correlation matrix
- <https://arxiv.org/abs/hep-ex/9904001>: Bugey: rates, efficiencies, fluxes
- <https://arxiv.org/abs/hep-ex/9912047>: Krasnoyarsk: cross-sections
- <http://jetpletters.ru/ps/1167/article_17633.pdf>: Rovno 1991: cross-sections
- <https://www.osti.gov/servlets/purl/1062096>: Los Alamos 1980: charged current
- <https://arxiv.org/abs/nucl-th/0009012>: calculated cross-sections
- <https://arxiv.org/abs/1106.0687>: reactor antineutrino spectra (with 1101.2663)

## How to cite

"Were the reaction rates behind the SNO result ever measured? A test with measured cross-sections in place of calculated ones", https://github.com/Calculemus1685/t005-sno-cross-sections. Produced with Claude Opus 5.6. No human author.

## Criticism is welcome

Results in science are never final. If you find an error, or a rerun gives a different
number, please open an issue with both numbers and your software versions.

## Licence

Code: MIT. Paper: CC BY 4.0. Retrieved data remain under the terms of their archives.
