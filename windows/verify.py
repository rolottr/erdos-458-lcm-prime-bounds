#!/usr/bin/env python3
"""Exact LCM, consecutive-prime and integer-window checks for Erdős #458."""

import argparse
import json
import math
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction


B458 = 2_000_000          # primes up to this bound (prime-gap scan)
L458 = 1_000_000          # lemma E458-C: every integer a in (32, L458]
LEMMA_THRESHOLD = 32      # conditional lemma: a > 32, window with <= 1 square and <= 1 higher power
SMALL_LCM = 200           # direct lcm cross-check bound


class CheckError(Exception):
    """A required statement failed."""


def require(cond, msg):
    if not cond:
        raise CheckError(msg)


# ---------------------------------------------------------------- sieves

def prime_sieve(limit):
    """Bytearray: sieve[n] == 1 iff n is prime (n <= limit)."""
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\0\0"
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\0" * len(range(i * i, limit + 1, i))
    return sieve


def primes_up_to(limit):
    sieve = prime_sieve(limit)
    return [n for n in range(2, limit + 1) if sieve[n]]


def prime_powers(limit):
    """Sorted list of (r^e, r) over primes r and exponents e >= 2 with r^e <= limit."""
    out = []
    for r in primes_up_to(math.isqrt(limit)):
        v = r * r
        while v <= limit:
            out.append((v, r))
            v *= r
    out.sort()
    return out


def lcm_upto(n):
    """Exact lcm(1..n)."""
    return math.lcm(*range(1, n + 1)) if n >= 1 else 1


def ratio_R(a, b, pps):
    """Product of the primes r having a power r^e (e >= 2) in (a, b], and the number of prime
    squares in (a, b].  `pps` is the sorted list from prime_powers."""
    R, squares, higher = 1, 0, 0
    for v, r in pps:
        if v <= a:
            continue
        if v > b:
            break
        R *= r
        if v == r * r:
            squares += 1
        else:
            higher += 1
    return R, squares, higher


def check_458_small(pLimit=SMALL_LCM):
    """E458-A: direct lcm cross-check of the identity lcm(1..q-1) = R * lcm(1..p) and of the
    inequality, for all consecutive primes p < q <= pLimit."""
    pps = prime_powers(pLimit)
    ps = primes_up_to(pLimit)
    checked = 0
    for p, q in zip(ps, ps[1:]):
        R = ratio_R(p, q - 1, pps)[0]
        require(lcm_upto(q - 1) == R * lcm_upto(p),
                f"E458-A: lcm(1..{q - 1}) != {R} * lcm(1..{p})")
        require(lcm_upto(q - 1) < p * lcm_upto(p),
                f"E458-A: conjecture fails at p={p}, q={q}")
        checked += 1
    return checked


def scan_prime_gaps(b458=B458, claim_max_num=None, claim_max_den=None, inject_violation=False):
    """E458-B/D: all consecutive primes p < q <= b458.  Returns a dict of exact statistics.
    `inject_violation` forges R := p in the gap (7, 11) (a planted fault for the self-test)."""
    ps = primes_up_to(b458)
    pps = prime_powers(b458)
    best_num, best_den = 0, 1
    best_at = None
    pairs = 0
    two_squares = 0
    risky = 0
    risky_list = []
    violations = 0
    for k, (p, q) in enumerate(zip(ps, ps[1:])):
        R, sq, hi = ratio_R(p, q, pps)
        if inject_violation and p == 7:
            R = p
        pairs += 1
        if R >= p:
            violations += 1
        if sq >= 2:
            two_squares += 1
        if sq >= 2 or sq + hi >= 3:
            risky += 1
            risky_list.append((p, q, R, sq, hi))
        if R * best_den > best_num * p:          # R/p > best, exact integer comparison
            best_num, best_den = R, p
            best_at = (k, p, q, R)
    require(violations == 0, f"E458-B: {violations} prime gaps with R >= p")
    require(two_squares == 0, f"E458-D: {two_squares} prime gaps with at least two prime squares")
    best = Fraction(best_num, best_den)
    if claim_max_num is not None:
        require(best == Fraction(claim_max_num, claim_max_den),
                f"E458-B planted claim: max R/p = {best}, not {claim_max_num}/{claim_max_den}")
    risky_ratio = max((Fraction(R, p) for p, q, R, sq, hi in risky_list), default=Fraction(0))
    return {"violations": violations, "two_squares": two_squares, "pairs": pairs, "max_ratio": best, "max_ratio_at": best_at, "risky": risky,
            "risky_max_ratio": risky_ratio, "risky_list": risky_list}


def check_458_lemma(l458=L458, threshold=LEMMA_THRESHOLD):
    """E458-C: for every integer a with threshold < a <= l458 and b = a + isqrt(4a) + 1 (so that
    b - a <= 2*sqrt(a) + 1): if the window (a, b] holds at most one prime square and at most one
    prime power of exponent >= 3, then R(a,b) < a.  Returns the list of integer windows
    (a, b, R, squares, higher) with R >= a (these hold three or more prime powers) and the smallest
    margin a/R among the windows covered by the lemma."""
    pps = prime_powers(l458 + math.isqrt(4 * l458) + 2)
    lo = 0
    hi = 0
    R = 1
    squares = 0
    higher = 0
    worst = None
    violations = []
    for a in range(1, l458 + 1):
        b = a + math.isqrt(4 * a) + 1
        while hi < len(pps) and pps[hi][0] <= b:
            v, r = pps[hi]
            R *= r
            if v == r * r:
                squares += 1
            else:
                higher += 1
            hi += 1
        while lo < hi and pps[lo][0] <= a:
            v, r = pps[lo]
            R //= r
            if v == r * r:
                squares -= 1
            else:
                higher -= 1
            lo += 1
        if a <= threshold:
            continue
        if squares <= 1 and higher <= 1:
            require(R < a, f"E458-C: a={a} b={b}: R={R} >= a with <= 1 square and <= 1 higher power")
            if worst is None or a * worst[1] < worst[0] * R:
                worst = (a, R)
        elif R >= a:
            violations.append((a, b, R, squares, higher))
    return violations, Fraction(worst[0], worst[1])


def self_test(case, fault):
    try:
        if case == "equality":
            scan_prime_gaps(10_000, inject_violation=fault)
        elif case == "maximum":
            num, den = (2, 3) if fault else (6, 7)
            scan_prime_gaps(10_000, num, den)
        elif case == "window":
            violations, _ = check_458_lemma(107)
            expected = [] if fault else [(107, 128, 110, 1, 2)]
            require(violations == expected, f"E458-C: windows {violations} != {expected}")
    except CheckError as error:
        print("VIOLATION:", error)
        raise SystemExit(10)
    print("CONTROL_OK", case)


def check_large_ranges(gaps):
    """The separator check reduces all multiple-event cases to the small scan."""
    with TemporaryDirectory() as tmp:
        binary = Path(tmp) / "range"
        source = Path(__file__).with_name("range.cpp")
        subprocess.run(["g++", "-std=c++17", "-O3", str(source), "-o", str(binary)], check=True)
        rows = subprocess.check_output([binary], text=True).splitlines()
    result = {}
    for exponent, row in zip((11, 12), rows, strict=True):
        limit, pairs = map(int, row.split())
        require(limit == 10**exponent, "wrong separator bound")
        result[f"F458_pairs_1e{exponent}"] = pairs
        for key in ("violations", "two_squares", "risky"):
            result[f"F458_{key}_1e{exponent}"] = gaps[key]
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", choices=["fault", "control"])
    parser.add_argument("case", nargs="?", choices=["equality", "maximum", "window"])
    args = parser.parse_args()
    if args.self_test and args.case:
        return self_test(args.case, args.self_test == "fault")
    if args.self_test or args.case:
        parser.error("self-test requires both mode and case")
    small_pairs = check_458_small()
    gaps = scan_prime_gaps()
    window_viol, worst = check_458_lemma()
    out = check_large_ranges(gaps)
    out["E458_A_pairs"] = small_pairs
    out["E458_B_pairs"] = gaps["pairs"]
    out["E458_B_max_ratio_num"] = gaps["max_ratio"].numerator
    out["E458_B_max_ratio_den"] = gaps["max_ratio"].denominator
    k, p, q, R = gaps["max_ratio_at"]
    out["E458_B_max_ratio_k"] = k
    out["E458_B_max_ratio_p"] = p
    out["E458_B_max_ratio_q"] = q
    out["E458_B_max_ratio_R"] = R
    out["E458_D_risky_gaps"] = gaps["risky"]
    out["E458_D_risky_max_ratio_num"] = gaps["risky_max_ratio"].numerator
    out["E458_D_risky_max_ratio_den"] = gaps["risky_max_ratio"].denominator
    out["E458_C_window_violations"] = len(window_viol)
    out["E458_C_window_violation_as"] = ",".join(str(a) for a, b, R, sq, hi in window_viol)
    out["E458_C_min_margin_a_over_R_num"] = worst.numerator
    out["E458_C_min_margin_a_over_R_den"] = worst.denominator
    out["E458_C_threshold"] = LEMMA_THRESHOLD
    print(json.dumps({key: str(value) for key, value in out.items()}, sort_keys=True))


if __name__ == "__main__":
    main()
