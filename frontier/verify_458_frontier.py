#!/usr/bin/env python3
"""Finite prime-gap scan, isolated witnesses and two model evaluations."""

import argparse
import json
import math
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import List, Sequence, Tuple

# First 32 terms of OEIS A400055 (1-indexed n = 1..32, corresponding to Lean k = 0..31)
OEIS_A400055_FIRST_32: Tuple[int, ...] = (
    1, 2, 1, 6, 1, 2, 1, 1, 15, 1, 2, 1, 1, 1, 7, 1,
    1, 2, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 55, 2, 1,
)

# Rows from Elkies's table of 0 < |x^3 - y^2| < sqrt(x) for x < 10^18 (plus the "so close!" row)
ELKIES_HALL_TABLE: Tuple[Tuple[int, int, int], ...] = (
    (1, 1641843, 5853886516781223),
    (2, 30032270, 38115991067861271),
    (3, -1090, 28187351),
    (4, -193234265, 810574762403977064),
    (5, -17, 5234),
    (6, -225, 720114),
    (7, -24, 8158),
    (8, 307, 939787),
    (9, 207, 367806),
    (10, -28024, 3790689201),
    (11, -117073, 65589428378),
    (12, -4401169, 53197086958290),
    (13, 105077952, 23415546067124892),
    (14, -1, 2),
    (15, -497218657, 471477085999389882),
    (16, -14668, 384242766),
    (17, -14857, 390620082),
    (18, -87002345, 12813608766102806),
    (19, 2767769, 12438517260105),
    (20, -8569, 110781386),
    (21, 5190544, 35495694227489),
    (22, -11492, 154319269),
    (23, -618, 421351),
    (24, 548147655, 322001299796379844),
    (25, -297, 93844),
    (26, 4090263, 16544006443618),
)


def is_prime_det(n: int) -> bool:
    """Miller–Rabin with the first 12 prime bases (Sorenson–Webster bound)."""
    if n >= 2**64:
        raise ValueError("outside supported primality range")
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        composite = True
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                composite = False
                break
        if composite:
            return False
    return True


def lucas_lehmer_mersenne(p: int) -> bool:
    """Deterministic Lucas-Lehmer primality test for M_p = 2^p - 1 (odd prime p >= 3)."""
    if p < 3 or not is_prime_det(p):
        return False
    m = (1 << p) - 1
    s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % m
    return s == 0


def exact_iroot(n: int, e: int) -> int:
    """Exact floor(n^(1/e)) via binary search."""
    if n < 0 or e < 1:
        raise ValueError("invalid root input")
    if n < 2 or e == 1:
        return n
    lo = 1
    hi = 1 << ((n.bit_length() + e - 1) // e + 1)
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if pow(mid, e) <= n:
            lo = mid
        else:
            hi = mid
    return lo


def prime_power_decomp(m: int) -> Tuple[int, int] | None:
    """Return (q, e) with q prime and e >= 2 if m = q^e, else None."""
    if m < 4:
        return None
    max_e = m.bit_length()
    for e in range(max_e, 1, -1):
        r = exact_iroot(m, e)
        if pow(r, e) == m and is_prime_det(r):
            return (r, e)
    return None


def sieve_primes(limit: int) -> List[int]:
    """Exact Sieve of Eratosthenes up to limit."""
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = 0
    is_p[1] = 0
    r = math.isqrt(limit)
    for i in range(2, r + 1):
        if is_p[i]:
            start = i * i
            is_p[start : limit + 1 : i] = b"\x00" * ((limit - start) // i + 1)
    return [i for i in range(2, limit + 1) if is_p[i]]


def check_gap_inequality(
    pk: int,
    pk1: int,
    prime_powers: Sequence[Tuple[int, int]],
    bound_num: int = 1,
    bound_den: int = 1,
) -> Tuple[bool, int, Fraction]:
    """Exact integer check of prod(q_i) * bound_den < pk * bound_num (strict inequality).

    For Erdős #458, bound_num=1, bound_den=1 checks exact prod(q_i) < pk.
    """
    prod = 1
    for q, e in prime_powers:
        val = pow(q, e)
        if not (pk < val < pk1 and e >= 2 and is_prime_det(q)):
            return (False, prod, Fraction(prod, pk))
        prod *= q
    ok = prod * bound_den < pk * bound_num
    return (ok, prod, Fraction(prod, pk))


def verify_small_lcm_exact(num_k: int) -> Tuple[bool, List[int]]:
    """Verify exact lcm_upto((k+1).nth Prime - 1) < k.nth Prime * lcm_upto(k.nth Prime)
    and exact valuation-transport identity for Lean 0-indexed k = 0..num_k-1.
    """
    primes = sieve_primes(5000)
    if len(primes) < num_k + 2:
        return (False, [])
    lcm_cur = 1
    cur_n = 1
    a400055: List[int] = []
    for k in range(num_k):
        pk = primes[k]
        pk1 = primes[k + 1]
        while cur_n < pk:
            cur_n += 1
            lcm_cur = math.lcm(lcm_cur, cur_n)
        lcm_pk = lcm_cur
        while cur_n < pk1 - 1:
            cur_n += 1
            lcm_cur = math.lcm(lcm_cur, cur_n)
        lcm_before_pk1 = lcm_cur

        pps: List[Tuple[int, int]] = []
        for m in range(pk + 1, pk1):
            dec = prime_power_decomp(m)
            if dec is not None:
                pps.append(dec)
        ok_gap, prod, _ = check_gap_inequality(pk, pk1, pps)
        if not ok_gap:
            return (False, a400055)
        if lcm_before_pk1 != lcm_pk * prod:
            return (False, a400055)
        if not (lcm_before_pk1 < pk * lcm_pk):
            return (False, a400055)
        a400055.append(prod)
    return (True, a400055)


def verify_direct_scan(limit: int, bound_num: int = 1, bound_den: int = 1):
    """Include the successor of the last prime <= limit, by Bertrand."""
    primes = sieve_primes(2 * limit)
    powers = {}
    for p in primes:
        v, e = p * p, 2
        if v > 2 * limit:
            break
        while v <= 2 * limit:
            powers[v] = (p, e)
            v *= p
            e += 1
    count, multiple, maximum = 0, [], Fraction(0)
    for p, q in zip(primes, primes[1:]):
        if p > limit:
            break
        count += 1
        events = [powers[m] for m in range(p + 1, q) if m in powers]
        ok, product, ratio = check_gap_inequality(p, q, events, bound_num, bound_den)
        if not ok:
            return (p, q), count, multiple, maximum
        maximum = max(maximum, ratio)
        if len(events) >= 2:
            multiple.append((p, q, product))
    return None, count, multiple, maximum


def verify_structural_threshold(p_min: int) -> Tuple[bool, int]:
    """Verify exact integer inequality (2 * p)^5 < p^6 (equiv. (2p)^(5/6) < p) for p = p_min.

    With pairwise coprime exponents in {2, 3, 4}, max reciprocal sum is 1/2 + 1/3 = 5/6,
    and Bertrand gives p_{k+1} < 2 p_k, so prod q_i < (2 p_k)^(5/6) < p_k iff 32 < p_k.
    """
    lhs = pow(2 * p_min, 5)
    rhs = pow(p_min, 6)
    return (lhs < rhs, rhs - lhs)


def verify_elkies_table() -> Tuple[bool, int, List[Tuple[int, int, int, int]]]:
    """Verify all 26 entries of Elkies's Hall table (x < 10^18) and find both-prime rows."""
    both_prime: List[Tuple[int, int, int, int]] = []
    for rank, k, x in ELKIES_HALL_TABLE:
        y2 = x * x * x - k
        if y2 <= 0:
            return (False, 0, [])
        y = math.isqrt(y2)
        if y * y != y2 or not (0 < x < 10**18) or (k*k < x) != (rank <= 25):
            return (False, 0, [])
        if is_prime_det(x) and is_prime_det(y):
            both_prime.append((rank, k, x, y))
    return (True, len(ELKIES_HALL_TABLE), both_prime)


def verify_near_miss_separated(a: int, b: int) -> Tuple[bool, int]:
    """Verify at least one prime lies strictly between min(a,b) and max(a,b)."""
    lo, hi = (a, b) if a < b else (b, a)
    for m in range(lo + 1, hi):
        if is_prime_det(m):
            return (True, m)
    return (False, 0)


def self_test(case, fault):
    num, den = (6, 7) if fault else (1, 1)
    if case == "scan":
        failed, count, _, _ = verify_direct_scan(500, num, den)
        if failed:
            print("VIOLATION: scan", failed)
            raise SystemExit(10)
        if count != 95:
            raise ValueError("incomplete scan")
    elif case == "gap":
        ok, product, ratio = check_gap_inequality(7, 11, [(2, 3), (3, 2)], num, den)
        if product != 6 or ratio != Fraction(6, 7):
            raise ValueError("unexpected gap product")
        if not ok:
            print("VIOLATION: gap", ratio)
            raise SystemExit(10)
    elif case == "threshold":
        ok, margin = verify_structural_threshold(32 if fault else 37)
        if not ok:
            print("VIOLATION: threshold margin", margin)
            raise SystemExit(10)
    print("CONTROL_OK", case)


def model_value(x):
    with localcontext() as ctx:
        ctx.prec = 50
        exponent = Decimal(29) / 30
        return format(6 * x**(-exponent) / (exponent * x.ln()), ".2e")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", choices=["fault", "control"])
    parser.add_argument("case", nargs="?", choices=["scan", "gap", "threshold"])
    args = parser.parse_args()
    if args.self_test and args.case:
        return self_test(args.case, args.self_test == "fault")
    if args.self_test or args.case:
        parser.error("self-test requires both mode and case")

    ok, products = verify_small_lcm_exact(500)
    if not ok or tuple(products[:32]) != OEIS_A400055_FIRST_32:
        raise ValueError("LCM identity or OEIS prefix mismatch")

    limit = 500000
    failed, count, multiple, maximum = verify_direct_scan(limit)
    if failed:
        raise ValueError(f"gap failure at {failed}")
    if multiple != [(7, 11, 6), (23, 29, 15), (113, 127, 55),
                    (2179, 2203, 39), (32749, 32771, 362)]:
        raise ValueError(f"unexpected gaps {multiple}")
    if verify_structural_threshold(32) != (False, 0) or not verify_structural_threshold(37)[0]:
        raise ValueError("structural threshold")
    if not lucas_lehmer_mersenne(127):
        raise ValueError("Lucas–Lehmer")
    m127 = 2**127 - 1
    ok, rows, both = verify_elkies_table()
    if not ok or both != [(14, -1, 2, 3)]:
        raise ValueError("Hall table")
    for a, b in [(73**3, 5**8), (1587809**3, 2000771023**2), (13**5, 71**3),
                 (41**5, 487**3), (1123**3, 37633**2)]:
        ok, separator = verify_near_miss_separated(a, b)
        if not ok:
            raise ValueError(f"no separating prime for {a} and {b}")
        print(f"{min(a,b)} < {separator} < {max(a,b)}")

    print(json.dumps({
        "DIRECT_LOCAL_LIMIT": str(limit),
        "DIRECT_LOCAL_GAPS": str(count),
        "MULTI_POWER_GAPS": str(len(multiple)),
        "MAX_RATIO_EXACT": str(maximum),
        "MAX_RATIO_FLOAT": format(Decimal(maximum.numerator) / maximum.denominator, ".6f"),
        "M127_EXACT": str(m127),
        "ELKIES_ROWS_CHECKED": str(rows),
        "ELKIES_BOTH_PRIME_COUNT": str(len(both)),
        "CRAMER_TAIL_M127": model_value(Decimal(m127)),
        "CRAMER_TAIL_3E48": model_value(Decimal("3.125e48")),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
