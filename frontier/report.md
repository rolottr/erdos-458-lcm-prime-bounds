# A finite scan and individual witnesses

The [verifier](verify_458_frontier.py) uses the zero-based prime index of
the [Lean statement](../reference/458.lean). Write $p<q$ for consecutive
primes, $R=L(q-1)/L(p)$ and $L(n)=\operatorname{lcm}(1,\ldots,n)$.

## Exact checks

For indices 0 through 499, the verifier computes both LCMs directly, then
reconstructs the product of prime bases by testing integer roots of every
intervening integer. It compares the first 32 products with
[OEIS A400055](https://oeis.org/A400055/b400055.txt).

A separate sieve generates all proper prime powers through twice the
left-endpoint bound. Bertrand's postulate ensures that the sieve also
includes the final successor. The scan records the maximum over **all**
gaps by rational comparison.

| Quantity | Value |
|---|---|
| Inclusive bound on $p$ | <!-- const:DIRECT_LOCAL_LIMIT -->500000<!-- /const --> |
| Consecutive pairs | <!-- const:DIRECT_LOCAL_GAPS -->41538<!-- /const --> |
| Gaps with at least two events | <!-- const:MULTI_POWER_GAPS -->5<!-- /const --> |
| Maximum $R/p$ | <!-- const:MAX_RATIO_EXACT -->6/7<!-- /const --> |
| Rounded display | <!-- const:MAX_RATIO_FLOAT -->0.857143<!-- /const --> |

The five gaps with multiple events are as follows.

| $p$ | $q$ | Events | $R$ |
|---:|---:|---|---:|
| 7 | 11 | $2^3,3^2$ | 6 |
| 23 | 29 | $5^2,3^3$ | 15 |
| 113 | 127 | $11^2,5^3$ | 55 |
| 2179 | 2203 | $3^7,13^3$ | 39 |
| 32749 | 32771 | $181^2,2^{15}$ | 362 |

## What a short gap would require

Suppose $q-p\le 2\sqrt p$. Two distinct integer $d$-th powers above $p$,
for $d\ge 2$, differ by more than $d p^{1-1/d}\ge 2\sqrt p$ by the
binomial theorem. Hence the event exponents are pairwise coprime. If
they were all at most four, at most one could be even, and at most one
could be three. The reciprocal sum would be at most $5/6$. For $p>32$,
Bertrand then gives $R\le q^{5/6}<(2p)^{5/6}<p$. The last comparison
is equality at 32 and strict at 37. Thus a failure in this regime
requires an exponent of at least five. This is a sufficient gap
hypothesis, distinct from Legendre's conjecture about consecutive squares.

## Isolated checks beyond the scan

Lucas–Lehmer proves that $2^{127}-1$ equals the prime
<!-- const:M127_EXACT -->170141183460469231731687303715884105727<!-- /const -->.
No gap can contain that value in its interior. This says nothing about
the other gaps below it.

For [Elkies's Hall table](https://people.math.harvard.edu/~elkies/hall.html)
the verifier reconstructs $y$ from $x^3-k=y^2$ in
<!-- const:ELKIES_ROWS_CHECKED -->26<!-- /const --> rows. The first 25 have
$k^2<x$ and the extra near miss has $k^2\ge x$. Exactly
<!-- const:ELKIES_BOTH_PRIME_COUNT -->1<!-- /const --> row has two prime
bases, namely $(x,y)=(2,3)$. This checks the listed rows only.
All primality calls other than Lucas–Lehmer use the first twelve prime
bases of Miller–Rabin with an enforced input bound of $2^{64}$, within
the [Sorenson–Webster range](https://arxiv.org/abs/1509.00864).
The code tests $y$ only if $x$ is prime.

Each middle entry below is a prime strictly between the outer values.
Each pair of powers therefore lies in different prime gaps.

| Lower power | Separating prime | Upper power |
|---|---:|---|
| $73^3$ | 389023 | $5^8$ |
| $2000771023^2$ | 4003084686476466541 | $1587809^3$ |
| $71^3$ | 357913 | $13^5$ |
| $487^3$ | 115501307 | $41^5$ |
| $37633^2$ | 1416242701 | $1123^3$ |

## Two heuristic evaluations

For the square, cube and fifth-power pattern, model a gap near $x$ by an
exponential variable with mean $\log x$ and treat the events as independent
with densities $x^{1/e-1}/\log x$. Combining the third gap moment with gap
density $1/\log x$ suggests integrating $6x^{-59/30}/\log x$ above $X$.
Its leading asymptotic term is $6X^{-29/30}/((29/30)\log X)$.

| $X$ | Rounded leading term |
|---|---|
| $2^{127}-1$ | <!-- const:CRAMER_TAIL_M127 -->7.79e-39<!-- /const --> |
| $3.125\times 10^{48}$ | <!-- const:CRAMER_TAIL_3E48 -->7.36e-49<!-- /const --> |

Only the expression is evaluated. The independence assumption is unproved,
and these numbers give no rigorous probability or exclusion bound.

## Scope of the historical figures

The **reported_only** section of [constants.json](constants.json) preserves
earlier counts for a direct scan through $10^8$, higher powers through
$10^{21}$, cube bases through $10^{10}$ compared with squares within
$10^5$, exponents at least five below $2^{127}-1$, and selected close
pairs through $3.125\times10^{48}$ with width $10^6$. The large searches
are outside this verifier. Some used probable primes beyond the proved
range of their tests. A high-power search alone can miss gaps containing
two prime squares, and a fixed width can miss larger gaps. None of these
counts establishes a verified range here.
