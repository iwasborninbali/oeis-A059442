#!/usr/bin/env python3
"""The fence bound against two classical lower bounds for diagonal Ramsey numbers (exact integer arithmetic).

Fence conjecture (A059442, comment of Jan 08 2024): R(m,n) <= B(m,n) = (2m-1)*T(2m-6+n, m) + m + 1, where T(N,k) is the
number of partitions of N into exactly k positive parts. For m = n = k:
  Erdos (1947):            C(N,k) * 2^(1 - C(k,2)) < 1               implies R(k,k) > N;
  Spencer (1975), Thm 2:   4 * C(k,2) * C(N,k-2) * 2^(1 - C(k,2)) < 1  implies R(k,k) >= N.
The first is applied at N = B, the second at N = B + 1; either one being true contradicts R(k,k) <= B.
Written by the guide on 29 Nov 2026 after the literature search pointed to Spencer's theorem.
"""
from math import comb


def T(N, k):
    P = [[0] * (k + 1) for _ in range(N + 1)]
    P[0][0] = 1
    for n in range(1, N + 1):
        for j in range(1, min(n, k) + 1):
            P[n][j] = P[n - 1][j - 1] + (P[n - j][j] if n - j >= j else 0)
    return P[N][k]


for k in range(66, 77):
    t = T(3 * k - 6, k)
    B = (2 * k - 1) * t + k + 1
    erdos = comb(B, k) * 2 < 2 ** comb(k, 2)
    spencer = 4 * comb(k, 2) * comb(B + 1, k - 2) * 2 < 2 ** comb(k, 2)
    print("k=%d T=%d B=%d Erdos:%s Spencer:%s" % (k, t, B, erdos, spencer))
