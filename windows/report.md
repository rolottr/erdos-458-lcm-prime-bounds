# Prime gaps and integer windows

## Exact reduction

For consecutive primes $p<q$ and $L(n)=\operatorname{lcm}(1,\ldots,n)$,
the exponent of a prime $r$ in $L(n)$ is the number of positive
integers $e$ with $r^e\le n$. Taking differences of these counts gives

$$
\frac{L(q-1)}{L(p)}=R(p,q)=
\prod_{\substack{p<r^e<q\\r\text{ prime},\ e\ge2}}r .
$$

The interval contains no prime and two different powers of the same
base would have ratio at least two, contrary to $q<2p$ by Bertrand.
The empty product is one.

If two prime squares occur, each base exceeds $\sqrt p$ and $R>p$.
Conversely, with at most two events and at most one square, the sum of
reciprocal exponents is at most $5/6$. Thus $R\le q^{5/6}<(2p)^{5/6}<p$
for $p>32$. The smaller primes pass the direct LCM check below.

Hence a failure needs two prime squares or at least three events.
Two squares in one gap have distance greater than $2\sqrt p+1$.
A uniform bound $q-p\le 2\sqrt p$ would rule this out. So would
Legendre's conjecture, which supplies a prime between every two
successive integer squares. In fact it would suffice for this obstruction
to separate the squares of consecutive **prime** roots by a prime.
The full problem implies this last separation property, since any
prime-free interval between such squares would put both in one gap.
Even a proof of separation would leave mixed triples to address.

## Exact finite checks

The [verifier](verify.py) uses a sieve of prime powers and scans consecutive
pairs, including endpoints at the stated upper limit when prime.

| Check | Result |
|---|---|
| A. Direct LCM identity and strict inequality for $q\le 200$ | <!-- const:E458_A_pairs -->45<!-- /const --> pairs |
| B. Strict inequality for $q\le 2\,000\,000$ | <!-- const:E458_B_pairs -->148932<!-- /const --> pairs |
| Maximum $R/p$ | <!-- const:E458_B_max_ratio_num -->6<!-- /const -->/<!-- const:E458_B_max_ratio_den -->7<!-- /const --> |
| First maximizing index, counting from zero | <!-- const:E458_B_max_ratio_k -->3<!-- /const --> |
| Maximizing gap | (<!-- const:E458_B_max_ratio_p -->7<!-- /const -->, <!-- const:E458_B_max_ratio_q -->11<!-- /const -->) |
| Product there | <!-- const:E458_B_max_ratio_R -->6<!-- /const --> |
| D. Gaps in B with two prime squares or at least three events | <!-- const:E458_D_risky_gaps -->0<!-- /const --> |
| Default for the maximum over an empty list | <!-- const:E458_D_risky_max_ratio_num -->0<!-- /const -->/<!-- const:E458_D_risky_max_ratio_den -->1<!-- /const --> |


## C. Why the prime-gap condition matters

For each integer $a$ above <!-- const:E458_C_threshold -->32<!-- /const -->
through $10^6$, put $b=a+\lfloor 2\sqrt a\rfloor+1$. Let $W$ be the
product of the bases of all proper prime powers in $(a,b]$. Unlike a
prime gap, this interval may contain primes, which do not contribute to
$W$. A sliding window inserts and removes one factor per event.

Among windows with at most one prime square and at most one higher
power, the least $a/W$ is
<!-- const:E458_C_min_margin_a_over_R_num -->104<!-- /const -->/<!-- const:E458_C_min_margin_a_over_R_den -->55<!-- /const -->.
Across all the tested windows, $W\ge a$ occurs
<!-- const:E458_C_window_violations -->4<!-- /const --> times, at
$a=$ <!-- const:E458_C_window_violation_as -->107,108,109,110<!-- /const -->.
Each contains $121,125,128$, with product $11\cdot5\cdot2=110$.
The prime 127 separates 125 from 128. These windows give no
counterexample to the original question.

## Extending the finite check by separating events

The [range check](range.cpp) enumerates all $r^e\le 10^{12}$ for prime
$r$ and $e\ge2$ by sieving bases through $10^6$ and iterating powers.
The first multiplication beyond the limit is at most $10^{18}$, within
the unsigned 64-bit range. For each adjacent pair of powers it searches
strictly between them for a prime by trial division with that same sieve.
Every composite in the search range has a prime divisor at most $10^6$.

The entire list of adjacent pairs without a separating prime is
$(8,9),(25,27),(121,125),(2187,2197),(32761,32768)$.
Any gap with two or more events must contain such a pair. All five
lie in [gaps already checked directly](../frontier/report.md), the last
ending at 32771. Outside the direct scan every gap with $q\le 10^{12}$
therefore has at most one event. An empty gap gives $R=1$, and a single
event gives $R<\sqrt{2p}\le p$. For $p\ge3$ either case even gives
$R/p<6/7$ since $2/3<36/49$. This proves that the direct maximum and
the three exceptional counts below carry over to both larger ranges.

| Upper limit on $q$ | Pairs | Violations | Two or more prime squares | At least three events or two prime squares |
|---|---:|---:|---:|---:|
| $10^{11}$ | <!-- const:F458_pairs_1e11 -->4118054812<!-- /const --> | <!-- const:F458_violations_1e11 -->0<!-- /const --> | <!-- const:F458_two_squares_1e11 -->0<!-- /const --> | <!-- const:F458_risky_1e11 -->0<!-- /const --> |
| $10^{12}$ | <!-- const:F458_pairs_1e12 -->37607912017<!-- /const --> | <!-- const:F458_violations_1e12 -->0<!-- /const --> | <!-- const:F458_two_squares_1e12 -->0<!-- /const --> | <!-- const:F458_risky_1e12 -->0<!-- /const --> |

To count pairs independently, compute $\pi(N)-1$. For each distinct
$v=\lfloor N/i\rfloor$ initialize $S(v)=v-1$. These arguments include
all integers through $\lfloor\sqrt N\rfloor$. For each prime $p$ in
ascending order through $\sqrt N$, update $v\ge p^2$ in descending order by

$$
S(v)\gets S(v)-\big(S(\lfloor v/p\rfloor)-S(p-1)\big).
$$

Before the update the survivors are primes below $p$ and integers whose
least prime factor is at least $p$. The subtraction counts exactly those
with least prime factor $p$ other than $p$ itself, by dividing them by $p$.
The test $S(p)>S(p-1)$ identifies the next prime. The required quotient
is available since $\lfloor v/p\rfloor=\lfloor N/(ip)\rfloor$.
The update order preserves the prior counts on the right, and $S(N)$
ends at $\pi(N)$. This count is independent of the separation argument.
