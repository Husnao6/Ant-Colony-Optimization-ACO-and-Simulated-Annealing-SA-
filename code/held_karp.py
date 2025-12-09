import itertools
import numpy as np

def held_karp(dist):
    n = len(dist)
    C = {}
    for k in range(1, n):
        C[(1 << k, k)] = (dist[0][k], 0)

    for size in range(2, n):
        for subset in itertools.combinations(range(1, n), size):
            bits = sum(1 << s for s in subset)
            for k in subset:
                prev_bits = bits & ~(1 << k)
                candidates = []
                for m in subset:
                    if m == k: continue
                    cost = C[(prev_bits, m)][0] + dist[m][k]
                    candidates.append((cost, m))
                C[(bits, k)] = min(candidates)

    bits = (1 << n) - 2
    result = []
    for k in range(1, n):
        result.append((C[(bits, k)][0] + dist[k][0], k))
    return min(result)[0]
