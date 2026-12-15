# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Mastomy2/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Mastomy2/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the make.fun bounty above: `main.py` (Python 3.13, standard
library only) reads up to 128 integers below 2^62 from `/input/<id>.in`
and writes each one's sum of all positive divisors to
`/output/<id>.out`. It factors by a primorial gcd for small primes, a
perfect-square check, deterministic Miller-Rabin below 2^64, and
Pollard-Brent with batched gcd and restart constants, then applies
the sigma product over prime exponents. Repeated inputs use a cache.
