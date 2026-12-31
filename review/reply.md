# Reply to the review of 30 December 2026 (T005-r2)

No result has changed: 4.53 standard deviations with the mean of three reactor experiments, 3.21 with Bugey alone, and a factor of 2.96 needed to remove the effect. What changed is what the paper says about them. Its summaries now say that the reactors measured antineutrinos, and the negative finding about muon and tau neutrinos has a stated range.
Both necessary corrections are right, and so are the smaller points except where house rules or the unreleased repository stand against them. Section and table numbers refer to the revised paper.

## 1. Reactor antineutrinos and solar neutrinos (material): right, corrected

**Checked.** Table 2 and Sections 5 and 8 of the reviewed version did name antineutrinos, but the opening, the abstract, contribution (i) and the conclusion did not. In our calculation the two neutral-current rates differ by 5.5% at 10 MeV. The charged-current reaction of antineutrinos ends in two neutrons and a positron, that of neutrinos in two protons and an electron. So theory is needed even at equal energy. The rules fixed in advance define the 3% for the whole step "from reactor antineutrinos to boron-8 neutrinos"; no number has to change.

**Changed.**
- The opening now answers the title question: nobody we know of measured the rate independently for neutrinos of the Sun's energies; reactors measured it for antineutrinos at about half the energy. The condition names both parts of the step.
- The abstract, contribution (i), the headings of Sections 6 and 8, the captions of Figures 1 and 2 and of Table 3, the limits, the conclusion, three rows of Table 4 and `report/paper.json` say the same.
- Section 5 describes the 3% as a transfer of measured over calculated across both the kind of particle and the spectrum.
- Section 4 has a new list with the state of each channel:

| channel | independent measurement found below 100 MeV |
|---|---|
| neutral current, neutrinos | none, for any type |
| neutral current, electron antineutrinos | reactors, 3.3 to 7.1 MeV |
| charged current, electron neutrinos | Los Alamos only, to 35%, median 41 MeV; none near 10 MeV |
| charged current, electron antineutrinos | reactors, median 6.0 MeV; other products |

**Not changed.** The title stays a question; the opening now answers it correctly.

## 2. Muon neutrinos on deuterium (material): right, corrected

**Checked.** The abstracts of both papers in INSPIRE (the full texts are closed): 1737 events of a muon neutrino on deuterium giving a muon and two protons at Argonne, 1138 quasielastic events at a mean energy of 1.6 GeV at Brookhaven. We also found a neutral-current reaction there that produces a pion (Phys. Rev. D 28, 2900). Two more searches found no neutral-current break-up into a proton and a neutron with muon or tau neutrinos.
Our rules had the words "at these energies"; the paper had lost them.

**Changed.**
- Section 4 opens with the range of the survey: break-up of the deuteron below about 100 MeV. A muon neutrino can make a muon on deuterium only from 110 MeV.
- The three higher-energy papers are cited as outside this range (references 15 to 17), marked as read in abstract only. The limits say that higher energies were not searched systematically.
- The caption of Table 2, Section 10 and the row of Table 4 are restricted accordingly. The row now covers electron neutrinos as well.
- The verdict on the book is more precise, and harder on the book: its sentence names no energy, and without such a limit it is wrong for muon neutrinos too.

## 3. What "effect gone" means (residual): right, added

**Checked.** With the factor 2.96 both fits give chi-squared 6.35, the reviewer's value; for a factor fixed beforehand the probability would be 0.042 (`code/joint_fit.py`).
**Changed.** Section 7 and the caption of Figure 2 define the term as zero fitted flux of other types with the other two rates as calculated. Section 7 gives the remaining 6.3 and says that it is no test of a factor chosen from the same data.

## 4. Three descriptions (minor): right, corrected

- **Bugey's 37.7 per day** is the difference between reactor on and off after correction for the software cuts (Tables 3 and 4 of hep-ex/9904001). "Raw counts" is gone; Section 7 and the caption of Figure 1 say what the number is.
- **SNO's blind data:** Table 5 now says that 90% of the data from the end of June 2000 on, about 30% of the total live time, were kept blind.
- **Krasnoyarsk:** Section 9 cites the efficiency for both neutrons, 0.416, from the simulation of the whole detector, in place of the two separate values. The paper does not print the step from there to its charged-current result, so we now write "should not need" the correction.

## 5. The simulation (residual): right, added

**Checked** in `code/coverage.py`. Both fits are repeated in every simulated experiment, in both versions, and the 191 counts only cases with a positive fitted flux of other types.
**Changed.** Section 9 gives the true values used (1.25, 0.70, flux 2.78), what is drawn, the sign condition, and the count without it (364, formula 398). The review says that the count checks one scenario only; four others had been run, and the paper now says so: 3.21 is worth at least 3.21 in all of them. It also says that the simulation is too small to test the formula at 4.53.

## 6. Attribution and sources (minor): partly followed

- **Identifiers:** added for Los Alamos and the Particle Data Group (DOI), the four JETP Letters papers and Heeger's thesis (INSPIRE record). The JETP papers now have titles, the KARMEN thesis its author, title and ISSN. INSPIRE lists no DOI for the JETP papers.
- **Not followed:** the PDF author field stays empty, because these papers name no author. The closing note and the wording of the review credit are fixed by house rules. The title page already names the model and its part in the work.
- **Code revision:** the public repository does not exist before release, so there is no identifier to print yet.

---

# Earlier reply

## Reply to the review of 29 December 2026 (T005-r1)

The main results have not changed: 4.53 standard deviations with the mean of three reactor experiments, 3.21 with Bugey alone, and a factor of 2.96 needed to remove the effect. The verdict by the rules fixed in advance is the same, but the paper now states the condition it rests on.
The stress tests did change. Finding 2 led to a harder test of Bugey, and one statement of the first version was wrong: with four unfavourable choices at once the reactor mean does fall below 3 (2.99 and 2.64; the paper had 3.59 and 3.14).
The reviewer is right on all six points in substance. Section and table numbers refer to the revised paper.

### 1. The step from reactor energies to SNO's energies (material): right, corrected

**Checked.**
- The source of the 3% (nucl-th/0008032, text after Fig. 8): the authors expect the next order of their expansion to contribute less than 3%. This is an estimate of what one calculation leaves out. It is not an error of the ratio between two spectrum averages.
- The factor confined to energies above 8 MeV: we get 3.6, as the reviewer does. Our main analysis reaches 3 standard deviations at a factor of 1.63 there, and Bugey alone at 1.07 (`code/joint_fit.py`, `results/joint_fit.json`).
- The 87 counts per day in Figure 1 do assume the factor 2.96 at reactor energies.

**Changed.**
- The condition now stands in the opening, the abstract, Section 5 (new paragraph "What is measured and what is not"), the heading of Section 6, the captions of Figures 1 and 2 and Table 3, the limits, the conclusion and the first, second and fourth rows of Table 4.
- Section 5 calls the 3% an adopted scenario and says what the source does and does not claim.
- Section 8 has a new paragraph on a deviation that begins above the reactor energies.
- Section 7 says that 2.96 holds with the other two rates as calculated.

**Not changed.** The value of 3% was fixed in advance and stays. The sensitivities of Section 8 stay, as the reviewer suggests: the error of the step could be 23% before the reactor mean falls to 3. The title also stays; the opening states the condition at once.

### 2. Neutron pairs at Bugey (material): right, corrected, and the test became harder

**Checked** in hep-ex/9904001, Section 3.3. The mean efficiency is 0.29, a source at the centre gave 0.41, and the pair efficiency is the square of the mean. The reviewer's formula is right. A calibration at the centre does not show that the efficiency is nowhere higher, so our "largest possible correction" was no bound.
A second detector points the same way: on our reading of the Rovno efficiencies, the mean square is 1.59 times the squared mean there. Our supposed limit for Bugey was 1.41.

**Changed.**
- Section 4 gives the formulas for seeing both neutrons and exactly one, says that the spread is not published, and names two assumed cases: detection probability 0 or 0.41, and a spread as at Rovno.
- The errors in this test now follow from the counts (`code/pairs.py`). Before, they were only scaled in proportion.

| case | reactor mean, before | now | Bugey alone, before | now |
|---|---|---|---|---|
| 0 or 0.41 | 3.88 | 3.63 | 2.42 | 2.51 |
| spread as at Rovno | not run | 3.26 | not run | 2.18 |
| four unfavourable choices at once | 3.59 | 2.99 | | |
| the same with the measured energy drift | 3.14 | 2.64 | | |
| without Bugey, the other three choices | not run | 4.20 | | |
| the same with the measured energy drift | not run | 3.69 | | |

- The "now" values for four choices use the Rovno spread. With 0 or 0.41 they are 3.36 and 2.93.
- The abstract, Section 9, Figure 3 and Table 7 carry the new values, including the two below 3. The rows without Bugey are new; Rovno and Krasnoyarsk print separate efficiencies for pairs and do not need this correction.
- "One reactor experiment alone does not carry the result" is now said of Bugey only. Our own numbers contradicted the wider statement: Rovno alone gives 4.26, Krasnoyarsk alone 4.08.

### 3. The fit could not be reconstructed (material): right, added

**Checked.** SNO's systematic errors as we use them contain no cross-section error; SNO prints that on a separate line (nucl-ex/0204008, Table II). Nothing is counted twice. A separate short calculation that used only the rounded matrices printed in the paper gives 5.36, 4.53, 3.21 and 3.96, the values of Table 3.

**Changed.**
- New Appendix B: predictions, chi-squared, both versions (errors on k and on ln k), the covariance matrix of the fluxes, the recipe for the cross-section errors with the three correlations, and Table 6 with every input and result. There are no other nuisance parameters and no boundary.
- The alternative is named: the other types have the same neutral-current rate as electron neutrinos, no charged current, and 0.1559 of the scattering rate. With no scattering at all the reactor mean gives 4.22, with twice as much 4.26.
- "Nominal" is added to the significance in the abstract, Section 5 and Tables 3 and 4.
- Section 10 now gives the goodness of fit of the hypothesis itself, which needs no assumption about other types: chi-squared 20.6 for 2 degrees of freedom with the reactor mean (4.1 standard deviations), 10.3 with Bugey alone (2.8). The first version said that rejecting the hypothesis needs no such knowledge; that is true of this test, not of Z.

### 4. The 4.3 of Chen, Heeger and Robertson (residual): right, corrected

**Checked** in nucl-th/0210073. Eq. 25 does choose 727 +/- 190 events for the main analysis. The later paragraph with 4.3 and 5.1 does not repeat or change the choice.

**Changed** in Section 6. With 727 we find 2.52 and 3.11, where they print 4.3 and 5.1. With the other count in their table we find 4.96 and 5.12. The second count reproduces the 5.1; neither reproduces the 4.3, which stays in the list of numbers we could not trace.

### 5. Two rows of the chain table (minor): right, corrected

Row 7 now gives 6.42 +/- 1.57 (statistical) +0.55 -0.58 (systematic), and Section 2 gives the same instead of "about 1.7". Row 9 separates the two statements: the excess shows active neutrinos other than electron neutrinos and does not exclude sterile ones beside them. Only reading the neutral-current flux as everything the Sun produced assumes that there are none. The table is now Table 5 in Appendix A.

### 6. Figure 2 and references (minor): right, corrected

The caption of Figure 2 says that the upper points are not measurements at one energy, and how their height is obtained: the ratio from the lower panel times the calculated antineutrino cross-section at the energy where the point is drawn. Reference 23 now has its title, both DOIs and the INSPIRE record number.

### Other remarks

- **Library versions** are now given in the availability statement.
- **An immutable revision** is not given. The repository does not exist publicly until the paper is released, so there is no identifier to print yet.
- **Figure 3**: the legend was moved away from the new rows.

DISAGREEMENT: none
