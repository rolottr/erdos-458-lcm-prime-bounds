# Exponent patterns and a necessary radical bound

Let $p<P$ be consecutive primes, $L(n)$ the least common multiple of
the positive integers through $n$, and an event a proper prime power
strictly between $p$ and $P$. The problem asks whether $L(P-1)<pL(p)$.
For earlier reductions and overlapping classifications, see
[Prior work](../PRIOR_WORK.md).

## Exact reduction

Write $g=P-p$. At a prime power $q^e$ the valuation of $L$ at $q$ increases by
one, and no other integer causes a jump. Thus

$$
 R=L(P-1)/L(p)=\prod_{p<q^e<P,\ q\ {\rm prime},\ e\ge2}q.
$$

Bertrand gives $P<2p$, so these bases are distinct. A failure is $R\ge p$.
Equality is impossible because $p$ is prime and every base is at most $\sqrt{P-1}<p$ by Bertrand.
Write $s=\sum 1/e$ over the events. When there is at least one event,
$p^s<R<P^s$. In particular any of the exponent submultisets
$(2,2),(2,3,4),(2,3,5)$ forces failure, with weights $1,13/12,31/30$.

**Proposition.** Suppose $p \ge 128$ and
$g\le p^{8/15}$. If there is a failure without any of the three patterns, there
are two distinct prime powers $U<V$ in the gap such that

$$
 \operatorname{rad}(U(V-U)V)^{10}<V^9 .
$$

Here the radical multiplies the distinct prime divisors. The triple $U+(V-U)=V$
is coprime. The converse from a small radical alone is not claimed.

**Proof.** Since $128^7>9^{15}$ and $(10/9)^{41}<128$, we have
$P/p\le1+p^{-7/15}<10/9$ and $P^{41}<p^{42}$. A failure therefore has $s > 41/42$.
Two exponents with a common divisor $d\ge3$ would produce distinct integer
$d$-th powers separated by more than $d p^{1-1/d}>g$. Hence exponents at least
three are distinct, and $3$ and $6$ cannot coexist. Let $a_1<\cdots<a_m$
be those exponents. There is at most one exponent two.

* Without a two we need at least four of the $a_i$, since
  $1/3+1/4+1/5<41/42$. The largest two are at least five and six respectively.
* With a two we need at least three. In fact if there were only two other
  events, the largest possible additional weight would be $1/3+1/7$
  or $1/4+1/5$, because $3$ excludes $4,5$ by the pattern assumptions
  and excludes $6$ by spacing. Both totals including $1/2$ are at most $41/42$.
  With three or more, if $a_1=3$ then $a_2\ge7$. Otherwise $a_1\ge4$.
  In both cases the largest two are at least five and six respectively.

Thus $1/a_{m-1}+1/a_m \le 11/30$.
Order the powers belonging to these two exponents by value as $U<V$.
Their bases are distinct primes. The radical is at most their product times $V-U$,
strictly below $V^{11/30}g\le V^{11/30+8/15}=V^{9/10}$. This proves the proposition.
The weight bound also applies without a square.
For instance $(3,4,5,7)$ has weight $389/420<41/42$.

**Short-gap refinement.** If $p\ge2^{62}$ and $g\le2\sqrt p$, failure forces
$(2,3,5)$ or a pair with $\operatorname{rad}(U(V-U)V)^4<V^3$.

Indeed $2\sqrt p\le p^{8/15}$ here. The same spacing argument now includes
$d=2$, so all exponents are pairwise coprime and $(2,2),(2,3,4)$ disappear.
Outside $(2,3,5)$ the two largest exponents are at least seven and eleven.

* Without a two, four exponents weigh at most $1/3+1/4+1/5+1/7<41/42$,
  as $3,4,5,6$ cannot coexist. Five pairwise coprime exponents need five
  distinct prime divisors, forcing the fifth to be at least eleven and the
  fourth at least seven.
* With a two, all remaining exponents are odd. If three is present, five and
  nine are excluded, so the next two are at least seven and eleven.
  Without three, three odd exponents add at most $1/5+1/7+1/9$ to $1/2$,
  insufficient. Four or more pairwise coprime odd exponents again suffice
  for the stated lower bounds by counting odd prime divisors.

The reciprocal sum is at most $18/77$.
The radical is therefore below $2V^{113/154}<V^{3/4}$, since
$3/4-113/154=5/308$ and $V>2^{62}$. The cutoff absorbs the factor two.
This is a numerical restriction on possible witnesses, with no assumption about abc.

## Checking the exponent bounds

The verifier enumerates subsets of exponents 3 through 18 with pairwise
gcd at most two and allows an extra square. It tests the forcing patterns
and, for the short-gap case, restricts to at most one even exponent. The
finite enumeration checks the arithmetic in the proof. The counting
arguments above cover exponents beyond that enumeration.

| Quantity | Value |
|---|---|
| Lower cutoff on the left prime | <!-- const:cutoff -->128<!-- /const --> |
| Strict lower bound on weight in a failure | <!-- const:mass -->41/42<!-- /const --> |
| Upper bound for the last two reciprocal exponents | <!-- const:cap -->11/30<!-- /const --> |
| Upper bound in the short-gap case | <!-- const:short_cap -->18/77<!-- /const --> |

## Why the reduction stops

1. **Two prime squares.** For consecutive prime roots $r<t$, the lack of a prime
   in $(r^2,t^2)$ puts both squares into one prime gap and forces $R>p$.
   Conversely two prime squares in a gap include a consecutive such pair.
   Thus the full target entails this precise prime-separation problem.
   [Baker–Harman–Pintz](https://doi.org/10.1112/plms/83.3.532) gives
   $g\ll p^{0.525}$ for sufficiently large $p$. This allows a root interval
   of length $O(p^{0.025})$. The implied upper bound on the root interval still grows with $p$. Legendre would suffice for this obstruction. Merely requiring
   at most one **prime** square leaves a fourth power possible as well.
2. **Higher powers.** Using a rational abc bound
   $V\le D\,\operatorname{rad}(U(V-U)V)^{11/10}$ in the proposition would
   force $V<D^{100}$. With a gap bound $g\le Kp^{21/40}$ the gap hypothesis
   holds for $p\ge K^{120}$ above the gap theorem's starting threshold.
   Hence under these inputs all sufficiently large failures reduce to the
   three forcing patterns. No abc estimate is assumed in the proposition. The implication gives no explicit usable cutoff without quantitative inputs. Even granting abc, this argument leaves the patterns themselves.
3. **Mixed triples.** Applied just to a cube and fifth power, the same radical
   estimate with abc at arbitrary positive epsilon gives separation
   $\gg_\epsilon p^{7/15-\epsilon}$. For a cube and fourth power the analogous
   exponent is $5/12$, and for a square and cube it is $1/6$.
   Each is below $0.525$. A fourth power and square are themselves squares,
   already requiring $g>2\sqrt p$. Legendre excludes that pair while leaving
   the square, cube and fifth power. A fixed-exponent logarithmic estimate of
   scale $\exp(-C\log r\log t)$ for $|a\log r-b\log t|$ would be weaker
   than elementary integer spacing for two growing bases. None of these
   inequalities excludes the requisite simultaneous cluster.

## Search for a counterexample

The [verifier](verify.py) compares trial division with a prime-power sieve on
<!-- const:gaps -->4202<!-- /const --> consecutive pairs with $P\le$
<!-- const:end -->40000<!-- /const -->, including direct iterated lcms for
$P\le1000$. It recovers the five known multiple-event gaps, starting at
$7,23,113,2179,32749$. All products are strictly below $p$.

* In [Elkies's Pell identity](https://abel.math.harvard.edu/~elkies/M263.12/index.html)
  specialize $(t+11)^2-2v^2=-4$. Taking $x=2(t^2+10t+5)$,
  $y=4v(t^2+4t-1)$ gives $x^3-y^2=13824t$. For positive $t$ the
  cube base is even and greater than two. The verifier checks 32 iterates
  from $(t+11,v)=(14,10)$ under multiplication by $3+2\sqrt2$.
* For the [Birch–Chowla–Hall–Schinzel and Elkies polynomials](https://web.math.pmf.unizg.hr/~duje/pdf/hall3.pdf#page=2),
  the former's $x=t(t^9+6t^6+15t^3+12)/9$ is even on the positive
  progression $t\equiv3\bmod 6$, with $x>2$. The verifier checks the first
  101 such values and the Elkies identity for $-500\le t\le500$.
  It tests the latter pair with fourth and fifth powers bracketing the cube.
* The primorial probe takes <!-- const:anchors -->389<!-- /const --> primes
  $q\le10^5$ with $q\equiv\pm1\bmod210$. Then one of $q^3\pm1$ is a
  multiple of 210. This enforces divisibility on a single side and supplies
  no long prime-free interval. Test both neighboring squares and bracketing
  fourth and fifth powers. In both triple probes no three distinct values
  fit the exploratory width $16\,\mathrm{bitlength}(x^3)^2$ for cube base $x$.
  The window is a choice for a probe. No bound on larger gaps follows.

For intuition only, model prime powers of exponent $e$ near $X$ by density
$X^{1/e-1}/\log X$. In a dyadic block a width $W$ then gives expected
$(2,3,5)$ counts of order $W^2 X^{-29/30}/\log^3 X$ before checking
prime separation. The sum over dyadic blocks converges for polylogarithmic
$W$. Dependence and exceptional gaps preclude an exclusion argument.
