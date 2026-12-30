# Erdős #458 · LCM bounds and prime powers in consecutive prime gaps

**Partial results · v0.1.0 · 30 December 2026**

For consecutive primes $p<q$, let $L(n)=\operatorname{lcm}(1,\ldots,n)$.
[Erdős #458](https://www.erdosproblems.com/458) asks whether
$L(q-1)<pL(p)$ always holds. **The problem remains open.** This package
gives necessary conditions for failure and verifies the inequality for
every pair with $q\le 10^{12}$. Larger finite checks have been reported
elsewhere.

## What could make the inequality fail?

Every time $n$ reaches a power of a prime $r$, the LCM gains one factor
of $r$. There are no primes strictly between $p$ and $q$, so

$$
R(p,q)=\frac{L(q-1)}{L(p)}
=\prod_{\substack{p<r^e<q\\r\text{ prime},\ e\ge2}}r.
$$

A counterexample needs $R\ge p$. Two prime squares in the gap suffice
because each base exceeds $\sqrt p$. Otherwise a counterexample needs
at least three proper prime powers. For example, $(7,11)$ contains
$8=2^3$ and $9=3^2$, yet $R=6<7$.

The [exponent argument](patterns/report.md) narrows the remaining cases.
Here $g=q-p$, and $\operatorname{rad}(n)$ multiplies the distinct prime
divisors of $n$.

* For $p\ge128$ and $g\le p^{8/15}$, a failure either contains one of the
  exponent patterns $(2,2),(2,3,4),(2,3,5)$ or contains prime powers
  $U<V$ with $\operatorname{rad}(U(V-U)V)^{10}<V^9$.
* For $p\ge2^{62}$ and $g\le2\sqrt p$, a failure forces $(2,3,5)$ or
  such a pair with $\operatorname{rad}(U(V-U)V)^4<V^3$.

The radical conditions are necessary in the respective residual cases.
This leaves open the separation of prime squares, the mixed patterns,
the residual pairs and gaps outside the hypotheses.

## Reproduced results

| Suite | Coverage and outcome |
|---|---|
| [Patterns](patterns/report.md) | 4,202 gaps with $q\le40\,000$, exponent subsets through 18, polynomial identities and 389 prime anchors |
| [Finite scan and witnesses](frontier/report.md) | Direct LCMs at zero-based indices 0–499, 41,538 gaps with $p\le500\,000$, five separating primes, 26 Hall rows and a Lucas–Lehmer check |
| [Gaps and windows](windows/report.md) | 148,932 gaps directly through $q\le2\,000\,000$, integer windows for $33\le a\le10^6$, then an event-separation check covering all 37,607,912,017 pairs with $q\le10^{12}$ |

The ranges overlap. The largest $R/p$ through $q\le10^{12}$ is $6/7$
at $(7,11)$. The only gaps with multiple events start at 7, 23, 113,
2179 and 32749. The large check searches for primes between consecutive
events and counts primes separately. It avoids iterating through every gap.

## Reproduce the checks

In a clean Git checkout on Linux with Bash, GNU coreutils, Git, Python
3.11 or newer and g++ with C++17 support, run

    ./verify.sh

No network or third-party Python packages are needed. The script checks
the SHA-256 manifest, tracked files, home paths, symlinks, the upstream
statement, and three Gate-0 suites. Each suite binds script digests,
recomputed results, marked values in its report and a reproducible output
receipt. Seven planted faults must fail with exit code 10 and the expected
diagnostic. Each restored control must succeed. The checks leave the
checkout unchanged.

Of 41 recomputed values, two are rounded evaluations of a heuristic
expression. No model enters an inequality check. The 14 historical fields
under **reported_only** in [the witness manifest](frontier/constants.json)
are preserved as data and excluded from the verified results. This
release makes no claim to a computational frontier at $2^{127}-1$ or beyond.

The [vendored statement](reference/458.lean) is the unmodified Apache-2.0
[file from Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/458.lean).
Its zero-based index 0 gives the pair $(2,3)$. Verification checks the
file digest and declaration text only. The upstream proof is a placeholder.

## Prior work and attribution

The [eight-source review](PRIOR_WORK.md) found no resolution on 30 December
2026. [Erdős Ledger](https://erdosledger.com/api/problems/458) and
[Erdős Problems AI](https://erdosproblems.ai/problems/458) listed #458 as open.
[Erdős Problem a Day](https://erdosproblemaday.com/problem/458) and
[MathMining](https://mathmining.xyz/) listed partial submissions.
[Palomar](https://data.palomar-registry.org/api/v1/results?q=erdos%20458)
returned no matching result. GitHub searches found earlier reductions,
conditional results and larger computations, including
[Zhu's formalization](https://github.com/bmryggdrasil/erdos458-lean).
The [upstream PR](https://github.com/google-deepmind/formal-conjectures/pull/4198)
touching the statement left it open. The [AI review](https://github.com/BoltonBailey/formal-conjectures-ai-review/tree/f8283af4375fe25618d75b115a5e95e4513fb7dc/audits/FormalConjectures/ErdosProblems/458)
addresses statement fidelity.

The reduction, reciprocal-exponent approach and finite range overlap
prior work, including [Bakkaoui's check to the same bound](https://zenodo.org/records/20675139).
No priority or record claim is made.

**Author** Nicolas Fernando Martini · [nmartini.dev@gmail.com](mailto:nmartini.dev@gmail.com)

[Apache-2.0](LICENSE) · [Citation](CITATION.cff)
