---
title: Were the reaction rates behind the SNO result ever measured? A test with measured cross-sections in place of calculated ones
field: particles
further_fields: [methodology]
abstract: >
  SNO's evidence for a change of neutrino type rests on calculated cross-sections for
  reactions on deuterium, with a quoted error of 1.3% for the neutral current. We found
  no independent measurement of either reaction with neutrinos at SNO's energies near
  10 MeV. Related reactions were measured: three reactor experiments with electron
  antineutrinos near 5 MeV, and one accelerator experiment, for the charged current
  only, with electron neutrinos at higher energies. We audit these measurements and
  repeat SNO's comparison with them. The reactors give a neutral-current rate of
  \(0.933\pm0.085\) times the calculated one. If the ratio of measured to calculated
  rate carries over from reactor antineutrinos to solar neutrinos, across both the kind
  of particle and the energy, within an adopted error of 3%, which rests on theory,
  “only electron neutrinos arrive” is rejected at a nominal \(4.53\) standard
  deviations on SNO's 2002 data (published: 5.3; our limit, fixed beforehand: 3). The
  error of this step could be 23% before the result falls to 3. To remove the effect,
  the true neutral-current rate for solar neutrinos would have to be \(2.96\) times the
  calculated one; the reactor data alone cannot exclude a deviation that begins above 8
  MeV. Single changes of errors, correlations and data move the result between \(3.26\)
  and \(5.28\). Four unfavourable choices at once give \(2.99\), or \(2.64\) with a
  larger error for the step to solar neutrinos; they include an assumed correction to
  the Bugey experiment, and without Bugey the values are \(4.20\) and \(3.69\). Bugey
  alone gives \(3.21\) and is fragile: no variation fixed beforehand brings it below 3,
  but five later ones do, down to \(2.18\). SNO's cross-section error uses none of
  SNO's own neutrino data. The Bugey paper prints antineutrino numbers about four times
  too high, so its two cross-sections per antineutrino are about four times too low;
  its event rates are not affected. We test a difference from unchanged electron
  neutrinos, not oscillation. Chen, Heeger and Robertson had already shown that the
  conclusion does not depend on the calculated short-distance nuclear physics.
keywords: [solar neutrinos, Sudbury Neutrino Observatory, neutral current, deuteron, neutrino cross-section, reactor antineutrinos, Bugey, Krasnoyarsk, Rovno, reanalysis]
licence: CC BY 4.0
language: en
provenance:
  model: Claude Opus 5.6
  tool: Claude Code
  operator: Alexander Unzicker
  method: >
    SNO's three published fluxes are compared under the hypothesis that only electron
    neutrinos arrive, with the calculated deuterium cross-sections replaced by reactor
    measurements with electron antineutrinos and their errors, carried over to solar
    neutrinos (kind of particle and energy) with an adopted error of 3%. Cases,
    statistic, the limit of 3 standard deviations and the rules for a verdict were
    written down (METHOD.md) after reading the published results and before any
    computation of our own. Tests added later are marked and do not enter the verdict.
    Automated review by OpenAI GPT-6.3 Astra (Codex) of earlier versions, verdicts:
    reject, then reject. The paper was amended afterwards; this version has not been
    reviewed again.
  human_review: false
reproducibility:
  data:
    - url: https://arxiv.org/abs/nucl-ex/0204008
      what: "SNO 2002: fluxes, errors, correlations"
    - url: https://arxiv.org/abs/nucl-ex/0610020
      what: "SNO 2007: table of systematic errors with signs"
    - url: https://arxiv.org/abs/nucl-ex/0502021
      what: "SNO 2005: fluxes with and without the spectrum assumption"
    - url: https://arxiv.org/abs/1109.0763
      what: "SNO 2011: combined fit and correlation matrix"
    - url: https://arxiv.org/abs/hep-ex/9904001
      what: "Bugey: rates, efficiencies, fluxes"
    - url: https://arxiv.org/abs/hep-ex/9912047
      what: "Krasnoyarsk: cross-sections"
    - url: http://jetpletters.ru/ps/1167/article_17633.pdf
      what: "Rovno 1991: cross-sections"
    - url: https://www.osti.gov/servlets/purl/1062096
      what: "Los Alamos 1980: charged current"
    - url: https://arxiv.org/abs/nucl-th/0009012
      what: calculated cross-sections
    - url: https://arxiv.org/abs/1106.0687
      what: reactor antineutrino spectra (with 1101.2663)
  code:
    - url: https://github.com/Calculemus1685/t005-sno-cross-sections
      what: the analysis code that produced every number and figure here
  environment: Python 3.12, numpy, scipy, matplotlib; curl, pdftotext, latexmk; 12 cores, about 2 minutes in total
  recompute: >
    python code/fetch_literature.py, then the commands of README.md from top to bottom;
    code/check_numbers.py compares every computed number of the paper with results/;
    code/make_figures.py and code/make_draft.py rebuild the paper.
ethics: true
---

# In plain words

The Sudbury Neutrino Observatory (SNO) counted neutrinos from the Sun in a tank of heavy water and concluded in 2002 that many of them change their type on the way to Earth.
To turn counts into numbers of neutrinos, one must know how readily a neutrino breaks up a heavy-hydrogen nucleus. SNO took this from a calculation. We asked whether anybody has measured it, and whether
SNO's conclusion holds with measured rates. Nobody we know of has measured it independently for neutrinos of the Sun's energies. What has been measured, at nuclear reactors and to about ten per cent, is how readily antineutrinos, the antiparticles of neutrinos, break up the same nucleus at about half the energy. Those rates agree with the calculation.
SNO's conclusion holds on one condition: this agreement must carry over from antineutrinos to neutrinos, and from the lower to the higher energies. That step rests on theory. With it, and with the average of three reactor experiments in place of the calculation, the idea that nothing but ordinary electron neutrinos arrives is still clearly rejected. For the effect to go away, the true reaction rate for the Sun's neutrinos would have to be three times the calculated one. The reactor experiments
found no such excess for antineutrinos at their energies; they cannot exclude one that begins only above them. One of the three experiments, Bugey, does not carry the result safely when used alone. We found no measurement of
this break-up with the other two types of neutrino at such low energies, so what the additional neutrinos are is not shown by these measurements.

SNO's evidence for a change of neutrino type rests on calculated cross-sections for reactions on deuterium, with a quoted error of 1.3% for the neutral current. We found no independent measurement of either reaction with neutrinos at SNO's energies near 10 MeV. Related reactions were measured: three reactor experiments with electron antineutrinos near 5 MeV, and one accelerator experiment, for the charged current only, with electron neutrinos at higher energies. We audit these measurements and repeat SNO's comparison with them.
The reactors give a neutral-current rate of \(0.933\pm0.085\) times the calculated one. If the ratio of measured to calculated rate carries over from reactor antineutrinos to solar neutrinos, across both the kind of particle and the energy, within an adopted error of 3%, which rests on theory,
“only electron neutrinos arrive” is rejected at a nominal \(4.53\) standard deviations on SNO's 2002 data (published: 5.3; our limit, fixed beforehand: 3). The error of this step could be 23% before the result falls to 3. To remove the effect, the true neutral-current rate for solar neutrinos would have to be \(2.96\) times the calculated one; the reactor data alone cannot exclude
a deviation that begins above 8 MeV. Single changes of errors, correlations and data move the result between \(3.26\) and \(5.28\). Four unfavourable choices at once give \(2.99\), or \(2.64\) with a larger error for the step to solar neutrinos; they include an assumed correction to the Bugey experiment, and without Bugey the values are \(4.20\) and \(3.69\).
Bugey alone gives \(3.21\) and is fragile: no variation fixed beforehand brings it below 3, but five later ones do, down to \(2.18\). SNO's cross-section error uses none of SNO's own neutrino data. The Bugey paper prints antineutrino numbers about four times too high, so its two cross-sections per antineutrino are about four times too low; its event rates are not affected.
We test a difference from unchanged electron neutrinos, not oscillation. Chen, Heeger and Robertson had already shown that the conclusion does not depend on the calculated short-distance nuclear physics.

# 1. The number between the counts and the claim

In 2002 the Sudbury Neutrino Observatory reported “direct evidence for neutrino flavor transformation” [1]. Its detector held heavy water, in which the hydrogen nuclei are deuterons, each made of one proton and one neutron. Solar neutrinos from the decay of boron-8 react there in three ways:

\[ \begin{aligned}\nu_e + d &\to p + p + e^- && \text{charged current (CC), electron neutrinos only,}\\
\nu_x + d &\to p + n + \nu_x && \text{neutral current (NC), all types $x=e,\mu,\tau$,}\\
\nu_x + e^- &\to \nu_x + e^- && \text{electron scattering (ES), mostly electron neutrinos.}\end{aligned} \]

SNO converted each count into the neutrino flux that would produce it. In units of \(10^6\) per cm\(^2\) and second the results were \(1.76\) (CC), \(2.39\) (ES) and \(5.09\) (NC). If only electron neutrinos arrived, the three numbers would agree. SNO stated the excess as a flux of
\(3.41\) of other types, \(5.3\) standard deviations above zero.

A count becomes a flux only after division by a cross-section, the probability of the reaction for a given flux. The two cross-sections on deuterium came from calculations, with errors of 1.3% (NC) and 1.8% (CC) [1]. A book by the researcher responsible for this work objects to the word “direct”: it asks how one knows how readily muon and tau neutrinos react with
deuterium “if there is no independent experiment on it” [2]. We treat this as a claim to be tested. The questions are: what has been measured, how precisely, at which energies, and does the conclusion survive if the measured errors replace the calculated ones?

#### What was already known.

The question whether SNO needs the calculated cross-section was answered in part in 2002. Butler, Chen and Vogel [3] derived the least certain constant of the calculation from reactor data. Chen, Heeger and Robertson [4] then left this constant free and found that
unchanged neutrinos fail at \(4.3\) standard deviations, or at \(5.1\) with the constant taken from reactors. They concluded that the hypothesis is excluded “even if SNO were to place no reliance at all on the theoretical calculations of short-distance physics”. The idea of the test is theirs. In their work, nuclear theory still supplies
the energy dependence and the relation between the two reactions.

#### What this paper adds.

(i) Cross-sections measured with reactor antineutrinos are used with their errors, without the theory that links the neutral to the charged current. Theory still supplies the step to solar neutrinos: the dependence on energy and the difference between antineutrinos and neutrinos. (ii) The question is inverted: by which factor would the rate have to be wrong? (iii) The measurements themselves are audited. (iv) The origin of SNO's cross-section error is traced, including whether any part of it
comes from SNO's own data. (v) SNO's later data are included. We searched for newer measurements up to 29 December 2026 and found none. A heavy-water detector of the COHERENT collaboration has been taking data at a neutrino source since 2023; its 2026 report gives no cross-section yet [5].

# 2. From light flashes to neutrino types

Table 5 in the appendix follows the analysis in ten steps and states where a model enters. Up to the selection of 2928 events out of 450,188,649 triggers [6] no neutrino theory is involved: triggering is a matter of the number of phototubes hit, and energy scale and neutron efficiency are set with radioactive sources and particle-transport codes.
Neutrino theory enters at three places.

First, the 2928 events are separated into three reactions by a fit to their distributions in energy, direction and position. In the main result the energy distributions assume the undistorted boron-8 spectrum. Without that assumption the NC flux becomes \(6.42\pm1.57\) (statistical) \(^{+0.55}_{-0.58}\) (systematic) [1]. Under the hypothesis tested here, unchanged electron neutrinos, the assumption is correct by construction.
Second, events become fluxes through the two calculated cross-sections. Third, the excess is called muon and tau neutrinos because the neutral-current rate is taken to be the same for all three types.

This paper is about the second place. Section 10 returns to the third.

# 3. Where the error of one per cent comes from

|  | 2002 | 2005 |  |  |  |
| --- | --- | --- | --- | --- | --- |
| term | NC | CC | NC | CC | origin |
| axial coupling of the nucleon | 0.6 | 0.6 | 0.5 | 0.5 | decay of the free neutron |
| difference of two calculations | 0.6 | 0.6 | – | – | comparison of [30] and [32]; not independent, one constant of the second was fitted to the first |
| radiative corrections | 0.1 | 0.3 | 0.1 | 0.3 | calculation; needs only the detector's threshold for photons |
| photons neglected by SNO | 0.0 | 0.7 | – | – | simulation of the detector |
| nuclear part | 1.0 | 1.0 | 1.0 | 1.0 | judgment of the authors [9]; fixed by the half-life of tritium |
| total as printed | 1.3 | 1.8 | 1.1 | 1.2 |  |

**Table 1.** *Every term of the cross-section error quoted by SNO, in per cent [1, 8], and its origin. None uses SNO's neutrino data. A dash means that the paper does not list the term. The 2002 terms for CC add up to 1.5% in quadrature, while SNO prints 1.8%; the difference is not explained in the paper, and we use the larger printed value.*

A circle would arise if the error assigned to the calculation relied on SNO's own neutrino counts. It does not (Table 1). The nuclear part, the largest term, is fixed by the half-life of tritium [9]. Its size of 1% is a judgment of the authors of the calculation: what they computed is 0.2% for the energy dependence and
0.5% from the tritium half-life. Values of the uncertain constant that do rest on solar neutrino data were published [4, 10], but SNO did not use them. Later work gives independent support to the calculation: a determination from chiral nuclear theory [11] and one from lattice computation [12] agree with it. On the other hand, Mosconi et al. [13]
put the spread between calculations at 2.3% (NC), 3.3% (CC) and 2% (ratio), about twice SNO's error.

SNO's combined analysis of 2011 [14] names no error for the deuterium cross-sections, neither in the text nor in its tables of systematic errors. Whether it was left out or not mentioned cannot be decided from the paper. Where we use that analysis with calculated cross-sections, we add the 2005 values.

# 4. What has been measured

|  | neutral current | charged current |  |  |  |
| --- | --- | --- | --- | --- | --- |
| experiment | value | ratio | value | ratio | source |
| Savannah River 1979\(^{\mathrm a}\) | \(2.33\pm0.55\) | \(0.69\pm0.16\) | \(0.92\pm0.25\) | \(0.79\pm0.21\) | [25] |
| Krasnoyarsk 1989 | – | – | \(1.10\pm0.30\) | \(0.94\pm0.26\) | [21] |
| Krasnoyarsk 1990 | \(3.00\pm1.00\) | \(0.89\pm0.30\) | \(1.10\pm0.20\) | \(0.94\pm0.17\) | [22] |
| Rovno 1990 | \(3.20\pm0.90\pm0.30\) | \(1.03\pm0.30\) | \(1.00\pm0.40\pm0.10\) | \(0.95\pm0.39\) | [18] |
| **Rovno 1991** | \(2.71\pm0.46\pm0.11\) | \(0.87\pm0.15\) | \(1.17\pm0.14\pm0.07\) | \(1.11\pm0.15\) | [20] |
| Bugey 1999, printed rates | \(3.29\pm0.42\) | \(1.06\pm0.14\) | \(1.10\pm0.23\) | \(1.04\pm0.22\) | [23, 19] |
| **Bugey, corrected**\(^{\mathrm b}\) | \(3.15\pm0.40\) | \(1.02\pm0.13\) | \(0.95\pm0.20\) | \(0.90\pm0.19\) | [3] |
| **Krasnoyarsk 2000** | \(3.09\pm0.30\) | \(0.92\pm0.09\) | \(1.05\pm0.12\) | \(0.90\pm0.10\) | [19] |
| Krasnoyarsk 2002, first\(^{\mathrm c}\) | \(3.35\pm0.31\) | \(0.99\pm0.09\) | \(1.08\pm0.09\) | \(0.92\pm0.08\) | [26] |
| Krasnoyarsk 2002, second\(^{\mathrm c}\) | \(3.27\pm0.30\) | \(0.97\pm0.09\) | \(1.12\pm0.07\) | \(0.96\pm0.06\) | [26] |
| **Los Alamos 1980**\(^{\mathrm d}\) | – | – | \(0.52\pm0.18\) | \(0.93\pm0.32\) | [24] |

**Table 2.** *All direct measurements we found of the break-up of deuterium by neutrinos or antineutrinos below 100 MeV. Reactor values are in \(10^{-44}\) cm\(^2\) per fission of the reactor fuel; the ratio compares with the calculation SNO used, folded with one reactor spectrum. Bold: used in the main analysis. The reactor experiments used electron antineutrinos, whose charged-current reaction is \(\bar\nu_e+d\to n+n+e^+\); Los Alamos used electron neutrinos. No measurement with muon or tau neutrinos was found in this range. \(^{\mathrm a}\) Closed source, not read; values second hand from [18, 19]; the experimenters revised them later. The ratio assumes pure uranium-235, because the fuel composition is not published. \(^{\mathrm b}\) After an unpublished erratum; second hand from [3]. \(^{\mathrm c}\) From abstracts only; two abstracts of the same work differ. \(^{\mathrm d}\) In \(10^{-40}\) cm\(^2\), averaged over the spectrum of muon decay.*

#### What the survey covers.

We looked for measurements of how often neutrinos or antineutrinos break up the deuteron, by the neutral or the charged current, at energies below about 100 MeV. We call them independent if they do not rest on SNO's own counts. Solar, reactor and stopped-muon neutrinos all lie there, and a muon neutrino cannot yet produce a muon on deuterium; that takes 110 MeV. Experiments at higher energies are left out. They exist: bubble chambers filled with deuterium recorded muon neutrinos at Argonne (\(1737\) events of \(\nu_\mu+d\to\mu^-+p+p\) [15]) and at Brookhaven (\(1138\) events at a mean energy of 1.6 GeV [16]), and Brookhaven also measured a neutral-current reaction that produces a pion [17]; Ref. [29] reviews this work. We read these three papers as abstracts only. They concern other reactions, at energies of the order of 1 GeV, and do not test the neutral-current break-up into a proton and a neutron near 10 MeV.

#### Which of SNO's inputs were measured.

Within this range the answer is different for each reaction.

- *Neutral current with neutrinos*, the reaction SNO used: no independent measurement found, for any of the three types.
- *Neutral current with electron antineutrinos*: measured at reactors, between 3.3 and 7.1 MeV.
- *Charged current with electron neutrinos*, the reaction SNO used: measured once, at Los Alamos, to 35% and at higher energies (median 41 MeV). Near 10 MeV no independent measurement was found.
- *Charged current with electron antineutrinos*: measured at reactors (median 6.0 MeV). The products are two neutrons and a positron instead of two protons and an electron.

The reactor measurements come from four sites (Table 2). In every experiment we could read, the value was obtained without the calculated cross-section of the reaction being measured, with one exception: Los Alamos [24] scaled a calculated spectrum to its counts. For the superseded Krasnoyarsk result of 1990 the origin of the subtracted charged-current share is not stated.

At a reactor, both reactions are recognised by free neutrons: one in the neutral reaction, two in the charged one. When one of two neutrons is missed, a charged-current event looks like a neutral-current event. All three experiments we use subtract this share with their own measured charged-current rate. This makes the two results of one experiment anticorrelated, and we keep that correlation.

Four findings of the audit matter for what follows.

#### The Bugey paper prints too many antineutrinos.

Riley et al. [23] give a flux table that amounts to 6.8 antineutrinos per fission between 2 and 8 MeV. At all energies together a fission yields only about \(6.1\) [18]. Against the reactor spectra of Huber and Mueller et al. [27, 28] the printed numbers are too high by a factor of
\(4.0\) above the NC threshold and \(4.4\) above the CC threshold. The headline values of \(6.08\times10^{-45}\) and \(9.83\times10^{-45}\) cm\(^2\) per antineutrino are therefore too low by these factors; about \(2.5\times10^{-44}\) and \(4.3\times10^{-44}\) would follow. The event rates and the expected rates in the same paper are consistent with the lower flux: with the printed flux table one would expect 300
neutral-current events per day, while the paper expects \(87.2\) and observes \(88.1\). Values per fission are not affected, and only those enter our analysis. The table has a bin width of 0.25 MeV, so a missing factor of one quarter is a likely cause, but we could not verify it. The unpublished erratum mentioned next may address this point; we did not contact the authors.

#### The corrected Bugey values cannot be traced.

Butler et al. [3] cite an unpublished erratum of October 2001 and list \(3.15\) (NC) and \(0.95\) (CC). The printed rates give \(3.29\) and \(1.10\). We could not find the erratum. We use the corrected pair, as fixed beforehand, and report the traceable pair beside it.

#### Bugey treated neutron pairs too simply.

Let \(p\) be the probability of detecting a neutron set free at a given place in the target, and \(\langle p\rangle=0.29\) its average over the target. If the two neutrons of a charged-current event are captured independently of each other, both are seen with probability \(\langle p^2\rangle\) and exactly one with
\(2(\langle p\rangle-\langle p^2\rangle)\). The paper uses \(\langle p\rangle^2\) and \(2\langle p\rangle(1-\langle p\rangle)\) [23], which is correct only if \(p\) is the same everywhere. It is not: a source at the centre gave \(0.41\). With \(f=\langle p^2\rangle/\langle p\rangle^2>1\) the true charged-current rate is lower by the factor \(f\); fewer lost neutrons are then subtracted, and the neutral-current rate is higher.
The paper does not give the distribution of \(p\), so \(f\) is unknown. We test two assumed values. If \(p\) is \(0.41\) in one part of the target and zero in the rest, \(f=1.41\); the neutral-current rate rises by 19% and the charged-current rate falls by 29%. This is not an upper limit, because a calibration at the centre does not show that \(p\) is nowhere larger.
At Rovno the pair efficiency was \(0.236\) [18, 20] and, on our reading of the printed efficiencies, the single one \(0.385\) before a pulse-height cut, which gives \(f=1.59\). The same spread at Bugey would mean changes of 25% and 37%.

#### A review prints a wrong unit.

Formaggio and Zeller [29] list the Savannah River values per fission, but the numbers are those per antineutrino.

#### Is the objection in the book correct?

Read broadly, as saying that no independent experiment on neutrino break-up of deuterium exists, it is wrong: Rovno, Krasnoyarsk and Bugey measured the neutral reaction with antineutrinos, without using its calculated rate, and Los Alamos the charged one with neutrinos. The sentence itself speaks of muon and tau neutrinos and names no energy. Without such a limit it is wrong for muon neutrinos too, because of the bubble-chamber experiments. For the neutral-current break-up at the energies of solar neutrinos, on which SNO's reading rests, it holds as far as our search goes.

# 5. How the test was done

#### The hypothesis.

Only electron neutrinos arrive, with the undistorted boron-8 spectrum. The fluxes from all three reactions must then agree. Rejecting this hypothesis shows a difference between the reactions. It does not show that neutrinos oscillate, or into what.

#### Measured cross-sections.

Let \(k_{\mathrm{NC}}\) and \(k_{\mathrm{CC}}\) be the true cross-sections divided by the calculated ones that SNO used. For SNO they are \(1\) with errors of 1.3% and 1.8%. We replace them by measured over calculated values. For each experiment we fold the calculation [30, 9], with SNO's radiative corrections, with one set of reactor spectra [27, 28]. Two errors are added:
5% for the flux of reactor antineutrinos, common to both reactions, and 3% for each reaction for the step from reactor antineutrinos to boron-8 neutrinos. This step transfers the ratio of measured to calculated rate from one kind of particle to the other and from one energy spectrum to the other at the same time. The 3% is a scenario that we adopt, not a derived error. Butler et al. [32] expect the terms left out of their calculation to contribute less than 3%. That is a statement about one calculation; it is not an error of the ratio between averages over two spectra and two kinds of particle, and it is not a Gaussian width. Section 8 therefore asks how large this error may become.

#### What is measured and what is not.

The reactor experiments fix the size of the rate for electron antineutrinos, averaged over reactor energies. Two things remain theory. One is the dependence on energy: the calculated shape and the radiative corrections enter the denominator of measured over calculated, and they carry the ratio to SNO's energies. The other is the difference between antineutrinos and neutrinos, which would be needed even if both had the same energy: in the calculation the neutral-current rates differ by 5.5% at 10 MeV, and the charged-current reactions have different products. All results below called “measured” hold on the condition that the ratio of measured to calculated rate is the same for reactor antineutrinos and for solar neutrinos, within the adopted error.

#### The statistic.

We fit SNO's three fluxes with and without neutrinos of other types, with their published correlations and with \(k_{\mathrm{NC}}\) and \(k_{\mathrm{CC}}\) allowed to move within their errors. The square root of the difference in \(\chi^2\) is the number of standard deviations, called \(Z\) below. It is a nominal significance, against one particular alternative: a second flux whose neutrinos react by the neutral current as electron neutrinos do. It is computed with errors on \(k\) and with errors on \(\ln k\); the smaller value counts. Appendix B writes out the fit with all matrices.

#### Cases.

The *reactor mean* combines Rovno 1991, Krasnoyarsk 2000 and Bugey: \(k_{\mathrm{NC}}=0.933\pm0.085\) and \(k_{\mathrm{CC}}=0.954\pm0.095\). The three agree with each other (\(\chi^2=0.61\) and \(1.46\) for 2 degrees of freedom). *Bugey alone* gives \(1.015\pm0.142\) and \(0.902\pm0.197\).
In a third case the charged-current value comes only from Los Alamos, \(0.930\pm0.323\), the one measurement with neutrinos instead of antineutrinos.

#### Rules fixed beforehand.

Before any computation of our own we wrote down what would count for and against SNO. For SNO: \(Z\ge3\) both for the reactor mean and for Bugey alone on the 2002 data, and a neutral-current factor needed to bring \(Z\) down to 2 that lies at least 3 standard errors above the reactor mean and above the upper 95% limit of every single measurement. Against SNO: \(Z<3\) for the reactor mean, or a cross-section error that rests on SNO's own data.
We knew the published results when we chose these limits, so they are not blind. A limit of 5 would have been missed by both cases.

#### Two checks of the code.

With SNO's own errors we obtain a flux of other types of \(3.42\) and \(Z=5.36\); SNO printed \(3.41\) and \(5.3\). The second check failed in one of four values. Our calculated reactor cross-sections were to agree within 8% with those printed by Krasnoyarsk and Rovno. The ratios are \(1.06\), \(1.05\) (NC) and \(1.095\), \(0.98\) (CC), so the
Krasnoyarsk charged-current value lies outside. Newer constants and a newer reactor spectrum explain it, and either one alone brings all four values inside; the results of the test were already on the screen when we found this. Undoing either change moves the reactor mean by at most \(0.05\) and Bugey alone down to \(3.05\).

#### The calculation itself.

We read the cross-sections of Nakamura et al. [30] in the arXiv version. The journal printed an erratum in 2006 [31] that was not accessible to us. Two calculations made after it [33, 34] agree with the numbers we use within 0.8% (NC) and 1.3% (CC) between 5 and 20 MeV.

# 6. The difference survives reactor rates, if they carry over to solar neutrinos

![Figure 1. Two concrete cases. Left: SNO's three fluxes of 2002, as SNO calculated them from its counts, with total errors. A mixture of neutrino types (solid) fits all three. Electron neutrinos alone fail on the neutral current, with calculated rates (dotted) and also when the rates may move within the errors of the reactor mean, carried over from antineutrinos to solar neutrinos with an error of 3% (dashed). Right: single neutrons per day at the Bugey reactor, from antineutrinos: rate with the reactor on minus rate with it off, corrected for events lost in the software cuts. The measured rate agrees with the calculated one. SNO's effect would need a neutral-current rate 2.96 times larger for solar neutrinos; if the same factor held for antineutrinos at reactor energies, Bugey should have found 87 per day (dotted). The panel does not test a factor that begins only at higher energies.](figures/two_cases.png)

| cross-sections on deuterium | 2002 [1] | 2005 [8] | 2011 [14] |
| --- | --- | --- | --- |
| calculated, SNO's errors | 5.36 | 7.69 | above 8 |
| measured, mean of three reactors | 4.53 | 6.16 | 6.59 |
| measured, Bugey alone | 3.21 | 3.75 | 2.62 |
| measured, charged current from Los Alamos | 3.96 | 5.11 | 2.02 |
| least certain nuclear constant free | 5.02 to 5.16 | – | above 8 |
| common factor free, ratio from theory | 4.95 | – | above 8 |

**Table 3.** *Nominal standard deviations at which “only electron neutrinos arrive” is rejected, for three SNO data sets. Rows marked “measured” assume that measured over calculated is the same for reactor antineutrinos and for solar neutrinos, within an adopted error of 3%. The verdict rests on the 2002 column, as fixed beforehand. The 2005 column was added after the results were known and uses the fluxes obtained without assuming the energy spectrum. The 2011 column is an approximation that uses only the ratio of charged to neutral current and leaves out electron scattering; this is why Bugey alone gives less there than in 2002. With the Super-Kamiokande scattering rate added it gives 5.55. A dash means not computed.*

With the reactor mean the hypothesis is rejected at \(Z=4.53\), with Bugey alone at \(3.21\) (Table 3). Both exceed the limit of 3. By our rule SNO's difference stands on the measured rates, on the condition of Section 5 that they carry over from reactor antineutrinos to solar neutrinos. As expected, it is weaker than the published \(5.3\). The left panel of Fig. 1 shows why it survives. The best that electron neutrinos alone can do with the reactor rates
is a flux of \(2.60\), with \(k_{\mathrm{CC}}\) pulled down to \(0.78\); this predicts \(2.71\) for the neutral current, where SNO found \(5.09^{+0.64}_{-0.61}\).

The result rests mainly on the neutral current against electron scattering. Without the charged current the reactor mean still gives \(3.87\). For Bugey alone, electron scattering is indispensable: without it, \(2.30\) remains. The scattering cross-section on electrons is calculated too, but it involves no nucleus.

If the least certain nuclear constant is left free, as in [4], we find \(5.02\) to \(5.16\); if a common factor of both cross-sections is left free and only their ratio is taken from theory with an error of 2%, \(4.95\). We could not reproduce the \(4.3\) of [4]. For their main analysis they choose the neutral-current count obtained without the spectrum assumption, \(727\pm190\) events (their Eq. 25). With it we find \(2.52\) for the free constant and \(3.11\) with the constant from reactors, where they print \(4.3\) and \(5.1\).
With the other count in their table, \(576.5\pm49.5\), we find \(4.96\) and \(5.12\), which reproduces the \(5.1\) but not the \(4.3\). The later paragraph that reports the two numbers does not say whether the count was changed.
If both cross-sections are left free independently, comparing the two reactions says nothing, by construction.

# 7. How wrong would the rate have to be?

![Figure 2. Neutral-current break-up of the deuteron: no measurement comes near the rate that would remove SNO's effect, but all were made with antineutrinos at lower energies and do not test a deviation that begins above them. Top: calculated cross-section with the 1.3% error claimed by SNO (the band is hardly wider than the line) and the three measurements of the main analysis. “Effect gone” means that the fitted flux of other types is zero, with the other two rates as calculated. The points are not measurements at one energy: each is the ratio from the lower panel multiplied by the calculated antineutrino cross-section at the energy where the point is drawn. Bottom: all neutral-current measurements divided by the calculation. Reactor experiments average over energies from 3.3 to 7.1 MeV (bar at the bottom, median marked). The points show this average as a ratio to the calculation; they are drawn side by side near the median of 5.0 MeV only to keep them apart, and their horizontal positions carry no information. Shaded: energies from which the middle 90% of SNO's neutral-current rate comes, with the median. SR: Savannah River 1979; R90, R91: Rovno; K90, K00, K02: Krasnoyarsk (K02 from the first of two abstracts); B: Bugey. Filled: main analysis.](figures/cross_section.png)

With the charged-current and scattering rates as calculated, SNO's flux of other neutrinos vanishes if the true neutral-current rate is \(2.96\) times the calculated one. At \(2.15\) times, 2 standard deviations would still be left, and at \(1.79\) times, 3 (Fig. 2). “Vanishes” means that the fitted flux of other types is zero. It does not mean that all three reactions then agree: charged current and electron scattering still differ, and \(\chi^2=6.3\) remains for 2 degrees of freedom. Since the factor is chosen from the same data, this number is no test of it. The reactor mean is \(0.933\pm0.085\). The highest upper limit (95%) of any single measurement is \(1.63\), from the superseded first result of Rovno, and 3 standard errors above the mean lie at \(1.19\). Both are well below \(2.15\), so the second condition for SNO is met.
For the charged current the rate would have to be \(0.53\) times the calculated one to bring the rejection down to 2 standard deviations; the reactor mean is \(0.954\pm0.095\).

The right panel of Fig. 1 makes the same point with the neutron rate itself. Bugey found \(37.7\pm2.0\) single neutrons per day, as the difference between reactor on and off and after correction for events lost in the software cuts. The calculated rate predicts 37.4; a rate 2.96 times larger at reactor energies would give 87.

# 8. The step from reactor antineutrinos to solar neutrinos

This is the strongest objection to our result. Reactors tested the neutral current between 3.3 and 7.1 MeV, with a median of 5.0 MeV. SNO used it between 5.9 and 12.8 MeV, with a median of 9.6 MeV, and 76% of its rate comes from above 8 MeV, where the reactor spectra used here end. The reactors sent antineutrinos, the Sun sends neutrinos; in the calculation
the two rates differ by 5.5% at 10 MeV. The bridge is theory, and the 3% we gave it is an adopted value.

How much does this matter? For the reactor mean the error of the step could be 23% before \(Z\) falls to 3; for Bugey alone, 10%. Put differently, the ratio of true to calculated rate would have to grow by a factor of \(3.2\) between reactor antineutrinos and solar neutrinos to remove the effect, whether through the energy or through the kind of particle, and by \(1.47\) to bring the reactor mean down to 3. For Bugey alone, a growth by \(1.06\) is enough for that.

#### A deviation that begins above the reactor energies.

The reactor data by themselves say nothing about the rate above 8 MeV. If the calculated rate were right below 8 MeV and too low by a constant factor above, a factor of \(3.6\) there would remove SNO's effect, and the reactor results would hardly change: extrapolated, only 0.8% of the reactor neutral-current rate lies above 8 MeV. In the main analysis a factor of \(1.63\) above 8 MeV brings the reactor mean down to 3, and \(1.07\) is enough for Bugey alone.
We know of no physical reason for such a step; in the calculations the rate is a smooth function of energy. But it is these calculations, not the reactor counts, that speak against it. For the charged current Los Alamos gives \(0.930\pm0.323\) of the calculated rate at much higher energy. For the neutral current we found no such measurement.

#### A smooth drift.

For the charged current such a drift can be measured. The comparison goes from antineutrinos to neutrinos as well as from low to high energy, so it tests both parts of the step together, though only to about 35%. The reactor mean at 6.0 MeV and Los Alamos at 41 MeV (medians) agree with a constant ratio: written as a power of the energy, the drift is \(-0.01^{+0.16}_{-0.24}\). We made this test after the results were known. If its error replaces the assumed 3% for both reactions, it amounts to 15% (NC) and 11% (CC). The reactor mean then gives \(4.59\) or \(3.79\), depending on whether the drifts of the
two reactions are taken as common or independent. Bugey alone falls to \(2.93\) or \(2.77\). That the neutral current drifts no more than the charged one, and that the drift follows a power law, are assumptions.

# 9. What else could change the result

![Figure 3. The reactor mean stays above the limit under every single change tested; Bugey alone does not, and neither does the mean when four unfavourable choices are combined. Each row changes the main analysis of the 2002 data in the way stated. Rows with one symbol concern only that case. The upper group was fixed before any computation, the lower one was added later. The four unfavourable choices are the Rovno-like spread for Bugey's neutron pairs, both added errors doubled, and SNO's systematic errors taken as opposite in the two reactions. The last two rows leave out Bugey and keep the other three. Where the measured energy drift is named, it replaces the 6%. Values: Table 7.](figures/variations.png)

#### The reactor mean survives every single change.

Single changes move it between \(3.26\) and \(5.28\) (Fig. 3). Leaving out any one experiment gives \(4.13\) to \(4.50\). If the errors of the three experiments were fully correlated, so that averaging gains nothing, \(4.07\) remains. The lowest value comes from the assumed Rovno-like spread for Bugey's neutron pairs; with detection probabilities of 0 or \(0.41\) it is \(3.63\). The mean falls to 3 at \(f=1.76\). Four unfavourable choices at once give \(2.99\), and with the measured energy drift instead of the doubled 3%, \(2.64\), both below the limit.
Since the size of the pair correction is unknown, the safer statement is the one without Bugey. The other two experiments should not need this correction, because they give an efficiency for seeing both neutrons of a pair: \(0.236\) at Rovno [18], and \(0.416\) at Krasnoyarsk, from a simulation of the whole detector (Table 2 of [19]). The Krasnoyarsk paper does not print the step from this value to its charged-current result. The values are \(4.50\) from these two, and \(4.20\) and \(3.69\) with the other three unfavourable choices. An error in the reactor flux, however large, does not bring the reactor mean below 3, because it shifts both reactions together. Krasnoyarsk also measured the well-known reaction on protons in the same detector. Dividing by it removes the flux altogether and gives \(k_{\mathrm{NC}}=0.96\pm0.10\) and, for that experiment alone, \(Z=4.05\).

#### Bugey alone is fragile.

No change fixed beforehand brings it below 3; the lowest value is \(3.03\). Five later ones do: \(2.93\) and \(2.77\) with the measured energy drift, \(2.91\) with the printed Bugey rates and the reactor spectrum of Kopeikin et al. [35] together, and \(2.51\) and \(2.18\) with the two assumed corrections for neutron pairs.
These two are stress tests, not estimates. But little is needed: Bugey alone falls to 3 already at \(f=1.12\). Bugey alone therefore does not carry SNO's 2002 result safely. This is a statement about Bugey: Rovno alone gives \(4.26\) and Krasnoyarsk alone \(4.08\). We tested these two with the main inputs only.

#### Later SNO data strengthen the result.

SNO's 2005 data [8], without assuming the energy spectrum, give \(6.16\) for the reactor mean and \(3.75\) for Bugey alone. Of the five changes above only the Rovno-like pair correction still brings Bugey below 3, to \(2.79\). For 2011 our approximation gives \(6.59\) and \(2.62\); the second number is low because electron scattering, on which Bugey alone depends, is left out there.

#### Three standard deviations mean three.

With errors of 14 and 20% the usual formula could fail. We therefore simulated 300,000 experiments in which only electron neutrinos arrive. The true values were those that fit SNO's data and Bugey's rates best under this hypothesis: \(k_{\mathrm{NC}}=1.25\), \(k_{\mathrm{CC}}=0.70\) and a flux of \(2.78\). Each simulated experiment draws SNO's three fluxes and the two reactor values anew within their errors, and both fits are repeated, with errors on \(k\) and on \(\ln k\). \(Z\) carries no sign, so we count only cases in which the fitted flux of other types is positive. Such an excess above \(3.21\) occurred 191 times; the one-sided formula predicts 199. With both signs it was 364 against 398. For four other sets of true values, two of them with the errors of the reactor mean, a nominal \(3.21\) is worth at least \(3.21\). The simulation is too small to test the formula at the \(4.53\) of the reactor mean, and it tests the formula, not the assumed errors.

# 10. What the additional neutrinos are

The hypothesis “only electron neutrinos” contains no other type, so whether it fits the data can be judged without knowing how others react. On the condition of Section 5 it fits badly with the reactor mean: \(\chi^2=20.6\) for 2 degrees of freedom, as rare as \(4.1\) standard deviations. With Bugey alone it is \(10.3\), or \(2.8\). The values of \(Z\) above are larger because they
compare with a particular alternative, and that alternative does assume how the other types react. Naming the excess needs this assumption too. SNO assumes that muon and tau neutrinos break up deuterium by the neutral current exactly as electron neutrinos do. On deuterium we found no measurement of this below 100 MeV; the experiments with muon neutrinos at about 1 GeV (Section 4) concern other reactions. Outside SNO the assumption is supported as follows. The couplings of electron and muon neutrinos to the
Z boson, compared in scattering on electrons, have a ratio of \(1.05^{+0.15}_{-0.18}\) [36]. Muon neutrinos of 29.8 MeV excite carbon-12 at the calculated rate, \(2.75\pm0.67\pm0.40\) against \(2.6\times10^{-42}\) cm\(^2\) [37]. For tau neutrinos we know only the decays of the Z boson; if nothing else invisible is produced there, their coupling is
\(0.47\pm0.10\), where \(0.5\) is expected (our arithmetic from [36]).

# 11. What is left without deuterium cross-sections

Scattering on electrons involves no nucleus. Super-Kamiokande measured its rate in ordinary water most precisely: as electron neutrinos, a flux of \(2.336\pm0.011\pm0.043\) [38]. By itself this number says nothing about types. Against three solar models [1, 14] it amounts to 40 to 48% of the expected flux, a deficit of \(3.35\) to \(5.44\) standard deviations.
That is a deficit against a solar model, and the errors are those of the models. The deuterium reactions are what frees the comparison from the solar model.

# 12. Limits of this work

- We test a difference between reactions. Oscillation, its parameters and its energy dependence are not tested.
- The step in energy and from antineutrinos to neutrinos rests on theory, and its error of 3% is adopted. The reactor data alone do not exclude a deviation above 8 MeV. We found no independent measurement of the neutral-current break-up with neutrinos of any type, and none of the charged-current reaction with neutrinos near 10 MeV.
- The survey of measurements ends at 100 MeV. Work at higher energies is named as an example and was not searched systematically.
- The measurements test the calculated rate to about 10%, for antineutrinos and at half the energy. They do not show that it is right to 1%.
- The spread of the neutron efficiency inside the Bugey detector is not published. Our two corrections are assumptions and set no upper limit.
- We use SNO's published fluxes, correlations and errors, not its events. The separation of the three reactions is taken over.
- The Bugey values of the main analysis are second hand. The Savannah River paper and the final Krasnoyarsk papers are closed and were not read; they enter as variations only. Heeger's thesis on a model-independent neutral-current rate [39] could not be retrieved.
- The 2005 comparison, the measured energy drift, the check with protons, the combined unfavourable choices, the tests of the pair correction, the test of a deviation above 8 MeV and the goodness of fit were added after the main result. They do not enter the verdict.
- Four published numbers could not be traced from open sources: the corrected Bugey values, SNO's 1.8% for the charged current in 2002, the cross-section error of SNO's 2011 analysis, and the \(4.3\) of [4].

An SNO physicist may object that we replace a calculation good to 1% by measurements good to 10%. This is true, and it is no criticism of SNO: the test asks what remains for a reader who accepts the rates measured with antineutrinos and takes from theory only the step to solar neutrinos. A sceptic may object that theory returns through this step. This is true as well; Section 8 states how large the error of that step may be.

# 13. Conclusion

The two reaction rates behind the SNO result were not measured independently for neutrinos of the energies SNO used, as far as we found. Related rates were: reactors measured both currents with electron antineutrinos, at lower energies and less precisely than they were calculated, and Los Alamos measured the charged current with electron neutrinos, at higher energies and to 35%. Those we use agree with the calculation within their errors. If the agreement found at reactors carries over to solar neutrinos, SNO's difference between the reactions stands on these measurements. The reactor data alone do not show that it carries over, neither in energy nor from antineutrinos to neutrinos; that remains the task of theory. Table 4 lists the findings with our confidence in each.

| finding | label |
| --- | --- |
| If measured over calculated is the same for reactor antineutrinos and solar neutrinos within 3%, “only electron neutrinos arrive” is rejected at a nominal \(4.53\) standard deviations with the mean of three reactor experiments (SNO 2002). | holds up |
| To remove the effect, the neutral-current rate for solar neutrinos would have to be \(2.96\) times the calculated one, the other rates being as calculated; reactors give \(0.933\pm0.085\) for antineutrinos at lower energies. | demonstrated |
| Bugey alone does not carry the 2002 result safely (\(3.21\); down to \(2.18\) in the tests made). | demonstrated |
| Reactors tested the neutral current with antineutrinos near 5 MeV, SNO used it with neutrinos near 10 MeV; the step rests on theory, and the reactor data alone do not exclude a deviation above 8 MeV. | demonstrated |
| SNO's cross-section error uses none of SNO's neutrino data. | holds up |
| The Bugey paper prints antineutrino numbers about four times too high. | demonstrated |
| Below 100 MeV no independent measurement of the neutral-current break-up of deuterium with muon, tau or electron neutrinos exists, as far as our search goes; the reactors used antineutrinos. | indicated |
| Four published numbers (Section 12). | not reproducible |

**Table 4.** *Findings and confidence labels. “Demonstrated”: follows from arithmetic or published data. “Holds up”: the claim survived our attempts to break it. “Indicated”: supported, but other readings are possible. “Not reproducible”: cannot be traced from open sources.*

What would help most is a neutral-current measurement on deuterium at 10 to 30 MeV with a neutrino flux known independently.

# Data and code availability

All code, results, input values and working files (METHOD.md with the rules fixed in advance, ASSUMPTIONS.md, DISCREPANCIES.md, OBJECTIONS.md) are at
https://github.com/Calculemus1685/t005-sno-cross-sections. README.md lists the commands that reproduce every number; code/check_numbers.py compares the computed numbers printed here with the result files. The papers used are not redistributed; code/fetch_literature.py downloads the open ones, and data/download_log.json holds address, date and SHA-256 checksum of each.
Computed with Python 3.12.13, numpy 2.5.2, scipy 1.18.0 and matplotlib 3.11.1.

# Appendix A. The analysis chain of SNO

| step | what | tier | where a model enters | source |
| --- | --- | --- | --- | --- |
| 1 light to phototube hits | 9456 phototubes record time and charge | E1 | none | [1] p. 2 |
| 2 trigger | 450,188,649 triggers; 191,312,560 pass the hit condition | E1 | no: number of hits, threshold far below the signal | [6] pp. 6, 21 Table II |
| 3 selection | 2928 events kept, 1 in 153,753 triggers | E1/E2 | cuts tuned on calibration sources; from the end of June 2000 on, 90% of the data (about 30% of the total live time) were kept blind in the signal region | [6] pp. 6, 21 Table II |
| 4 energy and position | scale set with a nitrogen-16 gamma source, 1.2% | E2 | simulation of electrons (EGS4) between source and neutrino events; no neutrino theory | [1] p. 2; [6] pp. 7, 11 |
| 5 neutron efficiency | 29.9 \(\pm\) 1.1% capture, 14.4% within volume and threshold; californium source | E2 | neutron transport code MCNP; no neutrino theory | [1] p. 2 |
| 6 background | 78 \(\pm\) 12 neutrons, 45 \(^{+18}_{-12}\) light events | E2 | photodisintegration cross-section of the deuteron from theory (1 to 2%) | [1] p. 3 Table I; [6] p. 35; [7] p. 29 |
| 7 separation into three reactions | 1967.7 CC, 263.6 ES, 576.5 NC | E3 | yes: shapes in energy, angle and radius from simulation with the boron-8 spectrum and the shape of the CC and ES cross-sections. Without the energy shape the NC flux is 6.42 \(\pm\) 1.57 (statistical) \(^{+0.55}_{-0.58}\) (systematic) | [1] pp. 4-5 |
| 8 events to fluxes | NC 5.09, CC 1.76, ES 2.39 | E3 | yes: absolute cross-sections on deuterium, NC 1.3%, CC 1.8%; a factor k in the NC cross-section moves the NC flux by 1/k | [1] pp. 4-5; [8] p. 27; [6] pp. 6, 56-57 |
| 9 fluxes to neutrino types | flux of other types 3.41, 5.3 standard deviations | E3 | yes: same neutral-current rate for all three types. The excess shows active neutrinos other than electron neutrinos and does not exclude sterile ones beside them; only reading the NC flux as everything the Sun produced assumes that there are none | [1] pp. 2, 5 |
| 10 combined analysis 2011 | total flux 5.25; survival probability | E3 | yes: as steps 7 to 9, and NC, CC and ES rates tied together by the condition that probabilities add to 1. No deuterium cross-section error is named in the text or in Tables XII to XXI | [14] pp. 3, 6, 22-26 |

**Table 5.** *From light to neutrino types. Tier: E1, instrument response; E2, needs accepted theory other than the claim itself; E3, exists only as a parameter of the model being fitted. Page numbers refer to the arXiv versions.*

# Appendix B. The fit written out

#### Prediction.

Let \(\phi_e\) be the flux of electron neutrinos and \(\phi_x\) that of the other types. The fluxes that SNO would derive with its calculated cross-sections are, in the order CC, NC, ES,
\[
\mu=\bigl(k_{\mathrm{CC}} \phi_e, k_{\mathrm{NC}} (\phi_e+\phi_x), \phi_e+0.1559 \phi_x\bigr), y=(1.76, 5.09, 2.39).
\]
The factor \(0.1559\) is the ratio of the electron-scattering rates of the other types and of electron neutrinos [6]. The other types are given the same neutral-current rate as electron neutrinos and no charged-current reaction. Under the hypothesis tested, \(\phi_x=0\).

#### Statistic.

We minimise
\[
\chi^2=(y-\mu)^{\mathsf T}C^{-1}(y-\mu)+(q-q_0)^{\mathsf T}Q^{-1}(q-q_0)
\]
over \(\phi_e\), \(\phi_x\) and \(q\). In one version \(q=(k_{\mathrm{NC}},k_{\mathrm{CC}})\) and \(Q=K\); in the other \(q=(\ln k_{\mathrm{NC}},\ln k_{\mathrm{CC}})\) and \(Q_{ij}=K_{ij}/(k_ik_j)\), with \(q_0=\ln k\). There are no other nuisance parameters. \(\phi_x\) may take either sign, so no boundary enters; every fit gives \(\phi_x>0\). \(Z\) is the square root of \(\chi^2(\phi_x=0)-\chi^2(\phi_x \text{free})\), and the smaller of the two versions counts.

#### Errors of SNO.

\(C\) is the sum of a statistical and a systematic part. The statistical errors are those on the side facing the hypothesis, \(0.06\) (CC), \(0.43\) (NC) and \(0.23\) (ES), with the printed correlations \(-0.520\) (CC, NC), \(-0.162\) (CC, ES) and \(-0.105\) (NC, ES). Each of the 14 systematic sources in Table XXIV of [6] shifts the three fluxes together, with the printed signs, in the direction that lowers NC; the products of these shifts are added.
These sources do not include the cross-sections, for which SNO prints a separate line [1]. The cross-section error therefore enters only through \(K\) and is not counted twice. In units of \((10^6 \mathrm{cm}^{-2} \mathrm{s}^{-1})^2\), order CC, NC, ES:

\[ C=\begin{pmatrix}
0.0118 & -0.0333 & 0.0064 \\
-0.0333 & 0.3727 & -0.0263 \\
0.0064 & -0.0263 & 0.0654 \\
\end{pmatrix}. \]

#### Errors of the cross-sections.

For the reactors
\[
K=V+0.05^2 k k^{\mathsf T}+0.03^2 \mathrm{diag}(k_{\mathrm{NC}}^2,k_{\mathrm{CC}}^2).
\]
\(V\) holds the errors of the mean, weighted with the inverse squares of the single errors, separately for NC and CC. Had the three experiments disagreed (\(\chi^2\) above 1 per degree of freedom), these errors would have been scaled up. Its off-diagonal element comes from the subtraction of charged-current events in each experiment, with correlations between NC and CC of \(-0.23\) (Rovno), \(-0.41\) (Krasnoyarsk) and \(-0.71\) (Bugey), derived from the printed efficiencies and rates.
For Los Alamos the 35% error of the measurement and the 3% are added, without correlation with NC. For SNO's own errors the terms common to both reactions in Table 1 give the off-diagonal element. Table 6 lists the numbers.

\setlength{\tabcolsep}{3.4pt}

|  | \(k_{\mathrm{NC}}\) | \(k_{\mathrm{CC}}\) | \(K_{\mathrm{NC,NC}}\) | \(K_{\mathrm{CC,CC}}\) | \(K_{\mathrm{NC,CC}}\) | version | \(\chi^2(\phi_x{=}0)\) | \(\chi^2(\text{free})\) | \(Z\) | fit alone |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SNO's errors | 1.000 | 1.000 | 1.69 | 3.24 | \(1.75\) | \(k\) | 28.90 | 0.169 | 5.36 | 5.0 |
| reactor mean | 0.933 | 0.954 | 73.08 | 90.25 | \(0.64\) | \(k\) | 20.56 | 0.003 | 4.53 | 4.1 |
| Bugey alone | 1.015 | 0.902 | 201.22 | 388.41 | \(-150.94\) | \(\ln k\) | 10.33 | 0.009 | 3.21 | 2.8 |
| CC from Los Alamos | 0.933 | 0.930 | 73.08 | 1044.57 | \(0.00\) | \(\ln k\) | 15.70 | 0.009 | 3.96 | 3.5 |

**Table 6.** *Cross-section factors, their covariance \(K\) in units of \(10^{-4}\), and the results of the fit to SNO's 2002 fluxes. The version (errors on \(k\) or on \(\ln k\)) is the one with the smaller \(Z\). Last column: how badly the hypothesis itself fits, as \(\chi^2\) with 2 degrees of freedom converted to two-sided standard deviations; no property of other neutrino types enters there.*

#### Dependence on the alternative.

If the other types did not scatter on electrons at all, \(Z\) would be \(4.22\) for the reactor mean and \(3.11\) for Bugey alone; if they scattered twice as strongly as calculated, \(4.26\) and \(2.94\).

# Appendix C. All variations

| variation | reactor mean | Bugey alone |
| --- | --- | --- |
| main result | 4.53 | 3.21 |
| reactor flux error doubled to 10% | 4.52 | 3.09 |
| energy step error doubled to 6% | 4.39 | 3.15 |
| both doubled | 4.39 | 3.03 |
| SNO systematics independent | 4.74 | 3.31 |
| SNO systematics fully correlated | 5.28 | 3.62 |
| deviation grows with energy as in the theory | 4.50 | 3.11 |
| other reactor spectrum | 4.52 | 3.05 |
| rates printed by Bugey | 4.57 | 3.08 |
| centred on the calculated rates | 4.45 | 3.33 |
| Savannah River included | 4.64 | – |
| Krasnoyarsk 2002, first abstract | 4.50 | – |
| Krasnoyarsk 2002, second abstract | 4.73 | – |
| SNO systematics opposite in NC and CC | 4.37 | 3.06 |
| SNO systematics as a share of the true rate | 5.10 | 3.36 |
| NC and CC errors of a reactor: correlation \(-0.99\) | 4.37 | 3.20 |
| NC and CC errors of a reactor: correlation \(+0.99\) | 5.07 | 4.33 |
| three reactor experiments fully correlated | 4.07 | – |
| without Rovno | 4.13 | – |
| without Krasnoyarsk | 4.22 | – |
| without Bugey | 4.50 | – |
| printed Bugey rates and other spectrum | – | 2.91 |
| measured energy drift, common to both reactions | 4.59 | 2.93 |
| measured energy drift, independent | 3.79 | 2.77 |
| Bugey neutron pairs: detection probability 0 or 0.41 | 3.63 | 2.51 |
| Bugey neutron pairs: spread as at Rovno | 3.26 | 2.18 |
| four unfavourable choices at once | 2.99 | – |
| the same with the measured energy drift | 2.64 | – |
| without Bugey, the other three choices | 4.20 | – |
| the same with the measured drift | 3.69 | – |

**Table 7.** *The values of Fig. 3: standard deviations against “only electron neutrinos arrive”, SNO 2002. A dash means that the variation does not apply to that case. Rows below the line were added after the main result. The repository lists further variations, among them all those for 2005 and 2011.*

# Closing note

Results in science are never final. The findings reported here depend on the data,
methods and sources available at the date of this paper. Further investigation,
independent repetition and criticism are welcome.

# References

1. Q. R. Ahmad et al. (SNO), *Direct evidence for neutrino flavor transformation from neutral-current interactions in the Sudbury Neutrino Observatory*, Phys. Rev. Lett. **89** (2002) 011301. `arXiv:nucl-ex/0204008`.
2. A. Unzicker, *Auf dem Holzweg durchs Universum*, ISBN 978-1-793-95233-2, ch. 18, p. 179 (first edition Hanser, Munich 2012; quoted passage translated from German).
3. M. Butler, J.-W. Chen, P. Vogel, *Constraints on two-body axial currents from reactor antineutrino-deuteron breakup reactions*, Phys. Lett. B **549** (2002) 26. `arXiv:nucl-th/0206026`.
4. J.-W. Chen, K. M. Heeger, R. G. H. Robertson, *Constraining the leading weak axial two-body current by SNO and Super-K*, Phys. Rev. C **67** (2003) 025801. `arXiv:nucl-th/0210073`.
5. M. Adhikari et al. (COHERENT), *The COHERENT experiment: 2026 update*. `arXiv:2602.15652`.
6. B. Aharmim et al. (SNO), *Determination of the \(\nu_e\) and total \(^8\)B solar neutrino fluxes with the Sudbury Neutrino Observatory phase I data set*, Phys. Rev. C **75** (2007) 045502. `arXiv:nucl-ex/0610020`.
7. B. Aharmim et al. (SNO), *Low-energy-threshold analysis of the phase I and phase II data sets of the Sudbury Neutrino Observatory*, Phys. Rev. C **81** (2010) 055504. `arXiv:0910.2984`.
8. B. Aharmim et al. (SNO), *Electron energy spectra, fluxes, and day-night asymmetries of \(^8\)B solar neutrinos from measurements with NaCl dissolved in the heavy-water detector*, Phys. Rev. C **72** (2005) 055502. `arXiv:nucl-ex/0502021`.
9. S. Nakamura et al., *Neutrino-deuteron reactions at solar neutrino energies*, Nucl. Phys. A **707** (2002) 561. `arXiv:nucl-th/0201062`.
10. A. B. Balantekin, H. Yüksel, *Constraints on axial two-body currents from solar neutrino data*, Phys. Rev. C **68** (2003) 055801. `arXiv:hep-ph/0307227`.
11. B. Acharya, S. Bacca, *Neutrino-deuteron scattering: uncertainty quantification and new \(L_{1,A}\) constraints*, Phys. Rev. C **101** (2020) 015505. `arXiv:1911.12659`.
12. M. J. Savage et al., *Proton-proton fusion and tritium \(\beta\) decay from lattice quantum chromodynamics*, Phys. Rev. Lett. **119** (2017) 062002. `arXiv:1610.04545`.
13. B. Mosconi, P. Ricci, E. Truhlík, P. Vogel, *Model dependence of the neutrino-deuteron disintegration cross sections at low energies*, Phys. Rev. C **75** (2007) 044610. `arXiv:nucl-th/0702073`.
14. B. Aharmim et al. (SNO), *Combined analysis of all three phases of solar neutrino data from the Sudbury Neutrino Observatory*, Phys. Rev. C **88** (2013) 025501. `arXiv:1109.0763` (2011).
15. K. L. Miller et al., *Study of the reaction \(\nu_\mu d\to\mu^-pp_s\)*, Phys. Rev. D **26** (1982) 537. `doi:10.1103/PhysRevD.26.537`. Argonne. Not openly accessible; abstract read, full text [not retrieved].
16. N. J. Baker et al., *Quasielastic neutrino scattering: a measurement of the weak nucleon axial-vector form factor*, Phys. Rev. D **23** (1981) 2499. `doi:10.1103/PhysRevD.23.2499`. Brookhaven. Not openly accessible; abstract read, full text [not retrieved].
17. N. J. Baker et al., *The exclusive neutral-current reaction \(\nu_\mu n\to\nu_\mu p\pi^-\) in the BNL 7-ft deuterium bubble chamber*, Phys. Rev. D **28** (1983) 2900. `doi:10.1103/PhysRevD.28.2900`. Not openly accessible; abstract read, full text [not retrieved].
18. A. G. Vershinskii et al., *Observation of the interaction of reactor antineutrinos with deuterons in neutral and charged current channels at the Rovno nuclear power station*, JETP Lett. **51** (1990) 94. http://jetpletters.ru/ps/1136/article_17192.pdf, INSPIRE record 304878. Rovno, first result.
19. Yu. V. Kozlov et al., *Antineutrino-deuteron experiment at Krasnoyarsk*, Phys. Atom. Nucl. **63** (2000) 1016. `arXiv:hep-ex/9912047`.
20. A. G. Vershinskii et al., *Measurement of the cross-sections for the interaction of fission antineutrinos with deuterons at the Rovno atomic power plant*, JETP Lett. **53** (1991) 513. http://jetpletters.ru/ps/1167/article_17633.pdf, INSPIRE record 324778. Rovno, final result.
21. G. S. Vidyakin et al., *Observation of a weak charged current in the interaction of reactor antineutrinos with a deuteron*, JETP Lett. **49** (1989) 151. http://jetpletters.ru/ps/1114/article_16855.pdf, INSPIRE record 285794. Krasnoyarsk, charged current.
22. G. S. Vidyakin et al., *Observation of weak neutral current in interaction of fission antineutrinos with deuterons*, JETP Lett. **51** (1990) 279. http://jetpletters.ru/ps/1139/article_17240.pdf, INSPIRE record 306221. Krasnoyarsk, neutral current.
23. S. P. Riley et al., *Neutrino-induced deuteron disintegration experiment*, Phys. Rev. C **59** (1999) 1780. `arXiv:hep-ex/9904001`. Bugey. Erratum of 22 October 2001, unpublished, cited after [3] [not retrieved].
24. S. E. Willis et al., Phys. Rev. Lett. **44** (1980) 522, `doi:10.1103/PhysRevLett.44.522`, read as author manuscript, https://www.osti.gov/servlets/purl/1062096. Los Alamos.
25. E. Pasierb et al., *Detection of weak neutral current using fission \(\bar\nu_e\) on deuterons*, Phys. Rev. Lett. **43** (1979) 96. `doi:10.1103/PhysRevLett.43.96`. Savannah River. Not openly accessible, not read [not retrieved]; revised in F. Reines, Nucl. Phys. A **396** (1983) 469c, also not read [not retrieved].
26. Yu. V. Kozlov et al., *Antineutrino-induced deuteron disintegration experiment at the Krasnoyarsk nuclear reactor*, first abstract: Phys. Atom. Nucl. **65** (2002) 1219, `doi:10.1134/1.1495020`; second abstract: Nucl. Phys. B (Proc. Suppl.) **110** (2002) 414, `doi:10.1016/S0920-5632(02)01526-8`. Both abstracts as given in INSPIRE record 592409, https://inspirehep.net/literature/592409; full texts not openly accessible, not read [not retrieved].
27. P. Huber, *On the determination of antineutrino spectra from nuclear reactors*, Phys. Rev. C **84** (2011) 024617. `arXiv:1106.0687`.
28. Th. A. Mueller et al., *Improved predictions of reactor antineutrino spectra*, Phys. Rev. C **83** (2011) 054615. `arXiv:1101.2663`.
29. J. A. Formaggio, G. P. Zeller, *From eV to EeV: neutrino cross sections across energy scales*, Rev. Mod. Phys. **84** (2012) 1307. `arXiv:1305.7513`.
30. S. Nakamura, T. Sato, V. Gudkov, K. Kubodera, *Neutrino reactions on the deuteron*, Phys. Rev. C **63** (2001) 034617. `arXiv:nucl-th/0009012`, version 2.
31. Erratum to [30], Phys. Rev. C **73** (2006) 049904. `doi:10.1103/PhysRevC.73.049904`. Not openly accessible, not read [not retrieved].
32. M. Butler, J.-W. Chen, X. Kong, *Neutrino-deuteron scattering in effective field theory at next-to-next-to-leading order*, Phys. Rev. C **63** (2001) 035501. `arXiv:nucl-th/0008032`.
33. G. Shen et al., *Inclusive neutrino scattering off the deuteron*. `arXiv:1205.4337`.
34. S.-I. Ando et al., *Neutrino-deuteron reactions at solar neutrino energies in pionless effective field theory with dibaryon fields*. `arXiv:1911.11307`.
35. V. Kopeikin, M. Skorokhvatov, O. Titov, *Reevaluating reactor antineutrino spectra*, Phys. Rev. D **104** (2021) L071301. `arXiv:2103.01684`.
36. Particle Data Group, *Review of particle physics*, Phys. Rev. D **110** (2024) 030001, `doi:10.1103/PhysRevD.110.030001`; Z boson listing, p. 43. https://pdg.lbl.gov/2024/listings/rpp2024-list-z-boson.pdf. The coupling ratio is quoted there from P. Vilain et al. (1994), not read.
37. M. Steidl, *Analyse der schwachen neutralen Stromreaktion \(^{12}\)C(\(\nu_\mu,\nu_\mu'\))\(^{12}\)C\(^*\)(\(1^+1\); 15.1 MeV) im KARMEN Experiment*, diploma thesis, report FZKA 5782 (Karlsruhe 1996), ISSN 0947-8620. https://publikationen.bibliothek.kit.edu/270039416.
38. K. Abe et al. (Super-Kamiokande), *Solar neutrino measurements using the full data period of Super-Kamiokande-IV*, Phys. Rev. D **109** (2024) 092001. `arXiv:2312.12907`.
39. K. M. Heeger, *Model-independent measurement of the neutral-current interaction rate of solar \(^8\)B neutrinos with deuterium in the Sudbury Neutrino Observatory*, thesis (2002), INSPIRE record 610117. The server refused the download on 29 December 2026; not read [not retrieved]. No number rests on it.
