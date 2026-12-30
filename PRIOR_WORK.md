# Prior work on Erdős #458

**Checked 30 December 2026.** The sources below yielded no complete
proof or counterexample. This is a dated search, with no claim of
priority or exhaustive coverage. The external computations and formal
proofs are described as reported by their authors or trackers. This
repository independently checks only the scope in the [README](README.md).

[Thomas Bloom's problem page](https://www.erdosproblems.com/458)
attributes the question to Erdős and Graham, *Old and New Problems and
Results in Combinatorial Number Theory* (1980), p. 91. It highlights
the obstacle of several prime squares in a single gap. The page showed
three comments and zero proof claims. [OEIS A056604](https://oeis.org/A056604)
records LCMs at primes and [A400055](https://oeis.org/A400055) records
the intervening products.

## 1. Erdős Ledger

The [API record](https://erdosledger.com/api/problems/458) was dated
26 December 2026 and classified the problem as open. Its seven reports include

* Hassane Bakkaoui's [reduction, classification and check to $10^{12}$](https://zenodo.org/records/20675139).
  This overlaps the full finite range reproduced here.
* Yifan Zhu's [exceptional-set bound and conditional results](https://aixiv.online/abs/2611.00013).
  The exponent classification and the role of $(2,3,5)$ are prior work.
* Nihal Vellaramkallingal Sulaiman's [reported check to $4\cdot10^{18}$ and conditional extension to $10^{24}$](https://zenodo.org/records/24982333)
  and [related work on Legendre's conjecture](https://zenodo.org/records/24982368).
* Mingxuan Wang's [proposed exceptional-set exponent near 0.13265](https://aixiv.online/abs/2612.05113)
  and [bound of $6p/7$ for gaps of length at most 106](https://zenodo.org/records/25413755).
  The latter claims equality only at $(7,11)$.
* Eduardo Villalobos Requena's [conditional reduction](https://erdosproblemaday.com/submission/ww3axp),
  also listed below.

## 2. Erdős Problems AI

The [tracker](https://erdosproblems.ai/problems/458) listed the problem
as open and falsifiable. Its [wiki](https://erdosproblems.ai/wiki/problems/primes/E0458)
documents the product formula in a 2025 discussion, the two-square
or three-event obstruction and earlier computations through $10^{12}$
and $10^{20}$. The upper range depends on an external distributed search.

## 3. Erdős Problem a Day

The [problem page](https://erdosproblemaday.com/problem/458) classified
the problem as open. Its [July write-up](https://erdosproblemaday.com/day/458-lcm-consecutive-prime-gap)
uses reciprocal exponents and reports a conditional range through $10^{20}$.
The five reader submissions are partial.

| Submission | Scope reported by the site |
|---|---|
| [Antoine Menauges](https://erdosproblemaday.com/submission/dzpjue) | Reduction and five multiple-event gaps, with limited reproducibility for the large scan |
| [Eduardo Villalobos Requena](https://erdosproblemaday.com/submission/ww3axp) | Lean implication from Legendre and a restriction to two events per gap for $p\ge127$ |
| [Villalobos Requena, follow-up](https://erdosproblemaday.com/submission/ezns2w) | Finite checks through $p\le10^{14}$ and a density-zero result |
| [thealex9817](https://erdosproblemaday.com/submission/6jnez4) | Verification for $q<2^{64}$ and the same five gaps |
| [Javier Corrochano](https://erdosproblemaday.com/submission/ri69hy) | Conditional verification through $q\le4.97025\cdot10^{27}$ using a finite Oppermann computation |

## 4. MathMining

[MathMining](https://mathmining.xyz/) listed those same five submissions
for 458 under partial claims, four marked verified and one marked partial.
They do not represent five additional independent results.

## 5. Palomar

[Palomar.org](https://palomar.org/) served an unrelated software archive.
In the [mathematics registry](https://palomar-registry.org/), revision
4680, searches for [erdos 458](https://data.palomar-registry.org/api/v1/results?q=erdos%20458)
and [erdos_458](https://data.palomar-registry.org/api/v1/results?q=erdos_458)
were empty. The five [numeric matches](https://data.palomar-registry.org/api/v1/results?q=458)
were unrelated.

## 6. GitHub repositories and code

Searches for [erdos-458](https://github.com/search?q=erdos-458&type=repositories)
and [erdos_458](https://github.com/search?q=erdos_458&type=repositories),
also run against code, surfaced the following relevant work.

* [Zhu's paper and Lean project](https://github.com/bmryggdrasil/erdos458-lean)
  separates assumptions from checked results. Its all-index implication
  uses Baker's explicit abc and a logarithmic prime-gap bound.
* [xiongzirui49-cpu](https://github.com/xiongzirui49-cpu/erdos-458-public)
  studies close powers, square windows and mixed patterns.
* [GeoYWang](https://github.com/GeoYWang/erdos-850-458) reports verification
  through $2^{64}$ and a gap-dependent extension through $10^{30}$.
* [RajveerKapoor](https://github.com/RajveerKapoor/erdos-work) reports
  $q\le1.10889\cdot10^{27}$ via a finite Legendre range.
* [Conjectures.io](https://github.com/conjectures-io/conjectures-contribution/tree/main/contributions/erdos-458)
  lists a spacing lemma for two prime squares. [Cheung Wang](https://isitsolved.com/journal/d07610949002)
  reports the equivalence and a check through index 100,000.
  Benchmark targets and proofs of subclaims such as the base case
  do not establish the universal inequality.

## 7. Formal Conjectures

The [pinned file](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/458.lean)
labels the question research open and ends the proof with a placeholder.
[PR 1212](https://github.com/google-deepmind/formal-conjectures/pull/1212)
introduced the question. [PR 2923](https://github.com/google-deepmind/formal-conjectures/pull/2923)
concerned a variant and closed without merging.

A paginated changed-file search over 2,559 open pull requests found
one path match, [PR 4198](https://github.com/google-deepmind/formal-conjectures/pull/4198).
Its [version of the file](https://github.com/huberfe/formal-conjectures/blob/1cda50fe1496260c6fe6177543542dcc7acca1fb/FormalConjectures/ErdosProblems/458.lean)
still contains placeholders for both the answer and proof.

## 8. Formal Conjectures AI Review

The [audit record](https://github.com/BoltonBailey/formal-conjectures-ai-review/blob/f8283af4375fe25618d75b115a5e95e4513fb7dc/audits/FormalConjectures/ErdosProblems/458/Erdos458-erdos_458.json)
rates the statement faithful, explaining the change from one-based to
zero-based indexing. It audits the formulation only. Neither open
[PR 2](https://github.com/BoltonBailey/formal-conjectures-ai-review/pull/2)
nor [PR 4](https://github.com/BoltonBailey/formal-conjectures-ai-review/pull/4)
changed the audit directory for 458.
