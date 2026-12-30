"""Finite probes for Erdős 458. All decisions use integers or fractions."""

import argparse
import itertools
import json
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod


def require(condition, label):
    if not condition:
        raise SystemExit(label)


def verify_gap(p, upper, ratio, events, bound):
    require(ratio == prod(q for q, e in events), f"quotient mismatch at {p}")
    require(all(p < q**e < upper for q, e in events), f"endpoint error at {p}")
    if ratio >= bound:
        print("VIOLATION:", json.dumps(dict(p=p, P=upper, R=ratio, strict_bound=bound)))
        raise SystemExit(10)


def primes_through(n):
    flags = bytearray([1]) * (n + 1)
    for i in range(2, isqrt(n) + 1):
        if flags[i]:
            flags[i*i::i] = bytes((n-i*i)//i+1)
    return [i for i in range(2, n+1) if flags[i]]


def trial_jump(n):
    for d in range(2, isqrt(n)+1):
        if n % d == 0:
            while n % d == 0:
                n //= d
            return d if n == 1 else 1
    raise SystemExit("unexpected prime inside gap")


def check_small(primes, end):
    events = {}
    for q in primes:
        e = 2
        while q**e <= end:
            events[q**e] = (q, e)
            e += 1
    small = [q for q in primes if q <= end]
    multi = []
    value = 2
    for p, upper in zip(small, small[1:]):
        old, ratio = value, 1
        found = []
        for n in range(p+1, upper):
            ratio *= trial_jump(n)
            if upper <= 1000:
                value = lcm(value, n)
            if n in events:
                found.append(events[n])
        if upper <= 1000:
            require(old * ratio == value, "lcm ratio")
            value = lcm(value, upper)
        verify_gap(p, upper, ratio, found, p)
        if len(found) > 1:
            multi.append((p, upper, ratio))
    require(multi == [(7,11,6), (23,29,15), (113,127,55),
                      (2179,2203,39), (32749,32771,362)], "reference gaps")
    require(small[:5] == [2,3,5,7,11], "zero indexing")
    print(json.dumps(dict(multiple=multi, last=small[-1])))
    return len(small)-1


def check_exponents(cut):
    require(9**15 < cut**7 and 10**41 < cut * 9**41, "crossover")
    for p in (cut-1, cut, cut+1, 10**6, 10**20, 2**127, 10**100):
        g = floor_root(p**8, 15)
        require(g**15 <= p**8 < (g+1)**15, "root boundary")
        require((p+g)**41 < p**42, "weight threshold")
    cap = F(11,30)
    require(cap + F(8,15) == F(9,10), "radical exponent")
    short_cut = 2**62
    short_cap = F(18,77)
    delta = F(3,4) - short_cap - F(1,2)
    require(short_cut**delta.numerator > 2**delta.denominator, "short-gap cutoff")
    require((short_cut//2)**delta.numerator < 2**delta.denominator, "preceding power of two")
    best = [F(0), F(0), F(0)]
    for n in range(19):
        for exps in itertools.combinations(range(3,19), n):
            if any(gcd(i,j) >= 3 for i,j in itertools.combinations(exps,2)):
                continue
            for square in (0,1):
                mass = F(square,2) + sum(F(1,i) for i in exps)
                if square and 3 in exps and (4 in exps or 5 in exps):
                    require(mass > 1, "forced triple")
                elif n < 4-square:
                    best[0] = max(best[0], mass)
                else:
                    best[1] = max(best[1], sum(F(1,i) for i in exps[-2:]))
                if (square + sum(i%2 == 0 for i in exps) <= 1
                        and mass > F(41,42) and not (square and 3 in exps and 5 in exps)):
                    require(n >= 2, "short gap pair")
                    best[2] = max(best[2], sum(F(1,i) for i in exps[-2:]))
    require(best == [F(41,42), cap, short_cap], "extremal exponent patterns")
    u, v = 3**5, 2**8
    require((v-u+2)**15 < (u-1)**8 and gcd(u,v) == 1, "synthetic window")
    require((3*2*(v-u))**10 < v**9, "radical on synthetic window")
    for value in best:
        print(f"exponent {value} = {float(value):.9f}, slack to 1 = {float(1-value):.9f}")
    return list(map(str, best))


def floor_root(n, e):
    lo, hi = 0, 1 << ((n.bit_length()+e-1)//e)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**e <= n:
            lo = mid
        else:
            hi = mid
    return lo


def poly(t, coefs):
    v = 0
    for a in coefs:
        v = v*t+a
    return v


def probe(family, param, cube, squares):
    width = 16*cube.bit_length()**2
    for e in (4,5):
        h = floor_root(cube,e)
        for z in (h,h+1):
            for y in squares:
                points = (cube,y*y,z**e)
                if len(set(points)) == 3 and max(points)-min(points) <= width:
                    print(json.dumps([family,param,e,y,z,points]))
                    return 1
    return 0


def check_families(primes):
    u, v = 14, 10
    for _ in range(32):
        t = u-11
        x, y = 2*(t*t+10*t+5), 4*v*(t*t+4*t-1)
        require(u*u-2*v*v == -4 and x**3-y*y == 8*1728*t, "Pell")
        require(x > 2 and x%2 == 0, "Pell factor")
        u, v = 3*u+4*v, 2*u+3*v
    for t in range(3,604,6):
        x,r = divmod(t*(t**9+6*t**6+15*t**3+12),9)
        y,s = divmod(2*t**15+18*t**12+72*t**9+144*t**6+135*t**3+27,54)
        require(r == s == 0 and 108*(y*y-x**3) == 3*t**6+14*t**3+27, "BCHS")
        require(x > 2 and x%2 == 0, "BCHS factor")
    hits = 0
    for t in range(-500,501):
        x = poly(t,[1,-2,33,-12,378,336,2862,2652,14397,9922,18553])
        y = poly(t,[1,-3,51,-67,969,33,10963,9729,96507,108631,
                    580785,700503,2102099,1877667,3904161,1164691])
        diff = poly(t,[4591650240,-5509980288,101934635328,58773123072,
                       730072388160,1151585880192,5029693672896])
        require(x**3-y*y == diff and x > 0, "Elkies")
        hits += probe("Elkies",t,x**3,[abs(y)])
    anchors = [q for q in primes if q%210 in (1,209)]
    for q in anchors:
        root = isqrt(q**3)
        hits += probe("primorial",q,q**3,[root,root+1])
    require(hits == 0, "inspect candidate parameters above")
    return len(anchors)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", choices=["fault", "control"], nargs="?", const="fault")
    args = parser.parse_args()
    if args.self_test:
        verify_gap(7,11,lcm(*range(1,11))//lcm(*range(1,8)),[(2,3),(3,2)],
                   6 if args.self_test == "fault" else 7)
        print("CONTROL_OK")
        return
    primes = primes_through(100000)
    end, cut = 40000, 128
    count = check_small(primes, end)
    mass, cap, short_cap = check_exponents(cut)
    anchors = check_families(primes)
    constants = dict(end=end, gaps=count, cutoff=cut, mass=mass, cap=cap, short_cap=short_cap, anchors=anchors)
    print(json.dumps(constants, sort_keys=True))


if __name__ == "__main__":
    main()
