#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using Integer = std::uint64_t;

Integer floor_root(Integer n) {
    Integer r = std::sqrt(n);
    while (r * r > n) --r;
    while ((r + 1) * (r + 1) <= n) ++r;
    return r;
}

// Sieve counts on the distinct quotients floor(n/i), initially counting 2..v.
// Just before processing p, survivors are smaller primes and numbers with
// least prime factor >= p. Remove p*m with p <= m <= floor(v/p) surviving.
Integer prime_count(Integer n) {
    const Integer r = floor_root(n);
    std::vector<Integer> small(r + 1), large(r + 1);
    for (Integer i = 1; i <= r; ++i) {
        small[i] = i - 1;
        large[i] = n / i - 1;
    }
    for (Integer p = 2; p <= r; ++p) {
        if (small[p] == small[p - 1]) continue;
        const Integer before = small[p - 1];
        const Integer end = std::min(r, n / (p * p));
        for (Integer i = 1; i <= end; ++i) {
            const Integer j = i * p;
            large[i] -= (j <= r ? large[j] : small[n / j]) - before;
        }
        for (Integer v = r; v >= p * p; --v)
            small[v] -= small[v / p] - before;
    }
    return large[1];
}

std::vector<Integer> primes_through(Integer r) {
    std::vector<bool> composite(r + 1);
    std::vector<Integer> primes;
    for (Integer p = 2; p <= r; ++p) {
        if (composite[p]) continue;
        primes.push_back(p);
        for (Integer m = p * p; m <= r; m += p) composite[m] = true;
    }
    return primes;
}

bool prime(Integer n, const std::vector<Integer>& primes) {
    for (Integer p : primes) {
        if (p * p > n) break;
        if (n % p == 0) return false;
    }
    return n >= 2;
}

int main() {
    constexpr Integer limit = 1'000'000'000'000;
    const auto primes = primes_through(floor_root(limit));
    std::vector<Integer> events;
    for (Integer p : primes) {
        for (Integer v = p * p; v <= limit; v *= p) events.push_back(v);
    }
    std::sort(events.begin(), events.end());

    std::vector<std::pair<Integer, Integer>> joined;
    for (std::size_t i = 1; i < events.size(); ++i) {
        const Integer a = events[i - 1], b = events[i];
        Integer n = a + 1;
        while (n < b && !prime(n, primes)) ++n;
        if (n == b) joined.emplace_back(a, b);
    }
    const std::vector<std::pair<Integer, Integer>> known{
        {8, 9}, {25, 27}, {121, 125}, {2187, 2197}, {32761, 32768}
    };
    if (joined != known) throw std::runtime_error("unexpected unseparated powers");

    if (prime_count(1'000'000) != primes.size())
        throw std::runtime_error("prime count disagrees with sieve");
    for (Integer n : {limit / 10, limit})
        std::cout << n << ' ' << prime_count(n) - 1 << '\n';
}
