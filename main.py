"""sigma(X), sum of all positive divisors, for up to 128 integers X < 2^62.

Reads /input/<id>.in (or $MAKEFUN_INPUT_DIR), writes /output/<id>.out
(or $MAKEFUN_OUTPUT_DIR). Factoring: one gcd against the primorial of
the primes below 1000 strips small factors, a square check splits prime
squares, deterministic Miller-Rabin for n < 2^64 proves primality, and
Pollard-Brent with batched gcd (restarting on the next constant when a
cycle closes empty) splits hard composites.
"""
import os
from math import gcd, isqrt

_sieve = bytearray(b"\x01") * 1000
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i:1000:_i] = b"\x00" * len(range(_i * _i, 1000, _i))
PRIMES = [i for i in range(1000) if _sieve[i]]
PRIMORIAL = 1
for _p in PRIMES:
    PRIMORIAL *= _p


def is_prime(n):
    # n is coprime to every prime below 1000 here. The seven bases
    # decide primality for all n < 2^64.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    """One proper factor of the odd composite n."""
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def factor(n, out, mult=1):
    if gcd(n, PRIMORIAL) > 1:
        for p in PRIMES:
            while n % p == 0:
                n //= p
                out[p] = out.get(p, 0) + mult
            if n == 1:
                return
    if is_prime(n):
        out[n] = out.get(n, 0) + mult
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out, mult * 2)
        return
    d = pollard(n)
    factor(d, out, mult)
    factor(n // d, out, mult)


def sigma(x):
    fac = {}
    factor(x, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    cache, lines = {}, []
    for x in nums[1:1 + nums[0]]:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
