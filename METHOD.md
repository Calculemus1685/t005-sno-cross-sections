# METHOD: T005, the reaction rates behind the SNO result

Written 2026-12-29, phase 1, and frozen. Later changes go to `DISCREPANCIES.md`, never here.

**What was known when this was written.** All SNO papers, the reactor and Los Alamos papers and the theory papers listed
in `code/sources.csv` had been read, so the published fluxes, errors and significances were known. In particular:
SNO states 5.3 standard deviations; its neutral-current flux is nearly three times its charged-current flux; and Chen,
Heeger and Robertson (nucl-th/0210073) had already reported 4.3 with the short-distance constant left free and 5.1 with
that constant taken from reactor data. The thresholds below are therefore not blind. No propagation of our own had been run.
One estimate by eye was made: a 35% error on CC cannot exclude a CC cross-section about a third of the calculated one at 3 standard deviations. Case b3 can
therefore hardly reach the threshold whatever SNO measured. For that reason it is reported but is not a condition.

**Prior work.** The question "does SNO's conclusion need the theoretical cross-section?" was asked and answered in 2002
by Chen, Heeger and Robertson within effective field theory. Butler, Chen and Vogel (nucl-th/0206026) derived the constant from reactor
data. New here: measured errors used without that theory, the factor by which the rate would have to be wrong,
the 2011 combination, and an audit of the measurements themselves.

## 1. What is tested

SNO counts events and divides by calculated cross-sections. k_NC and k_CC are true cross-section over the one SNO used.
True fluxes are phi_NC/k_NC and phi_CC/k_CC. **H0:** only electron neutrinos arrive, with the undistorted boron-8 spectrum, so
the fluxes from the two reactions are equal (phi_mutau = 0).
Rejecting H0 says the rates differ from the expectation for unchanged electron neutrinos. It does not say that neutrinos
oscillate; that is not tested here.

## 2. Statistic

Z = square root of the increase in chi-squared when phi_mutau is fixed at 0, all other quantities refitted. Published
covariance for the fluxes: statistical correlations as printed, each systematic source fully correlated or anticorrelated
between reactions with the sign in nucl-ex/0610020 Table XXIV. k_NC and k_CC are constrained by Gaussian terms.
Z is calculated twice, with the terms in k and in ln k. **The smaller Z decides.** Asymmetric errors: the side facing H0.

**Gate.** With SNO's own errors the code must return phi_mutau = 3.41 within 0.05 and Z = 5.3 within 0.3 for the 2002 paper.
If not, the failure is recorded and explained before any other case is run.

For arXiv:1109.0763 the inputs are Phi_B, c0, c1, c2 with their correlation matrix; H0 is a survival probability of 1 at all
energies (c0 = 1, c1 = c2 = 0). This extrapolates a Gaussian far from its centre, so Z is reported only as "above" a
value, capped at 8. Electron scattering is contained in these inputs and its share is stated as an approximation.

## 3. Cases

- **(a) SNO's errors.** 2002: CC 1.8%, NC 1.3%.
- **(b) Measured errors.** For each reactor experiment r = measured / calculated, folding the calculated cross-section
  (nucl-th/0008032 with the corrections SNO applied) with one reactor spectrum. k is centred on r, not on 1.
  - **b1, main.** Weighted mean of Rovno 1991, Krasnoyarsk 2000 and Bugey after erratum, separately for NC and CC. If chi-squared
    per degree of freedom exceeds 1, the error is scaled up; it is never scaled down. Added in quadrature: 5% for the reactor
    flux, fully correlated between NC and CC, and 3% for the step from reactor antineutrinos to boron-8 neutrinos,
    uncorrelated.
  - **b2, single experiment.** Bugey alone, its own CC, no theory value anywhere in the subtraction.
  - **b3, strict.** NC as in b1. CC only from the one direct measurement with neutrinos (Los Alamos), 35%.
  - Variation: k centred on 1 with the same errors; Krasnoyarsk 2002 values (abstract only); Savannah River included.
- **(c) Theory free.** c1: the constant L1,A free and common to both reactions. c2: a common factor free, ratio NC/CC from theory
  with its 2% spread (nucl-th/0702073). c3: k_NC and k_CC each free: the NC-CC comparison then says nothing by
  construction, and only section 5 remains. This is stated, not counted as a failure.

Gate for (b): the folded calculation must match the theory values printed by Krasnoyarsk (3.18, 1.07) and Rovno (2.96, 1.08,
in 1e-44 cm2 per fission) within 8%.

## 4. The inverted question

F0: the k_NC at which phi_mutau = 0 exactly, k_CC = 1. F3 and F2: the smallest k_NC > 1 at which H0 is no longer rejected at 3
and at 2 standard deviations, SNO's experimental errors kept, cross-section otherwise exact. The same for k_CC < 1.

## 5. Without cross-sections on deuterium

Electron scattering at SNO and Super-Kamiokande against the solar-model flux, with the solar model's error. A deficit there is
a deficit against a solar model, not by itself evidence of a change of type.

## 6. Decision rules, fixed now

Threshold: **3 standard deviations** for "the difference stands"; 5 is reported as "as strong as published".

**Supports SNO**, both required:
- S1: Z >= 3 in b1 **and** b2, for the 2002 paper.
- S2: F2 lies at least 3 standard errors above the b1 mean of r_NC, **and** above the upper 95% limit of every single direct
  NC measurement read or listed.

**Supports the objection**, either suffices:
- O1: Z < 3 in b1.
- O2: the theoretical error rests on SNO. Test: list every input to the cross-section error SNO used. If removing those derived
  from SNO data raises that error by more than a factor 2, O2 holds.

| outcome | reported as |
|---|---|
| S1 and S2, not O2 | SNO's difference stands on measured cross-sections |
| Z >= 3 in b1, but not in b2 | stands on the reactor average, not on a single experiment |
| Z in b3, any value | reported beside the verdict: what neutrino data alone can show |
| S1 without S2, or the reverse | undecided, both numbers given |
| O1 or O2 | the objection holds in that respect |

**The statement in the book** (corpus/holzweg.txt, ch. 18, p. 179) asks how readily "these two", the muon and tau neutrino, react with
deuterium "if there is no independent experiment on it". The brief shortens this to "no independent experiment". Two readings, judged separately:
- *Broad:* no direct measurement of neutrino break-up of deuterium. False if one exists for the NC reaction whose value does not use the
  calculated NC cross-section.
- *Narrow:* none with muon or tau neutrinos at these energies. False if one is found.
H0 contains electron neutrinos only, so rejecting it does not need the narrow measurement. Reading the excess as muon or tau neutrinos with
the calculated rate does; it assumes that the neutral current is the same for all three types. The paper must state this
assumption and what tests it outside SNO.

**Expected:** the difference survives with a smaller significance than published. That is a valid result.

Phase 4 varies: the 5% and 3% (each doubled), correlation of systematics (0 and 1), energy dependence of k (constant factor against
L1,A), the reactor spectrum (Huber-Mueller against Kopeikin). These are checks; they do not change the verdict above but are
printed beside it, and any that crosses 3 is named in the abstract.
