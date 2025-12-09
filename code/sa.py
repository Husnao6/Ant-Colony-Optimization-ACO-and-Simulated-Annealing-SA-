import numpy as np
import random
import math
import time

def tour_length(tour, dist):
    return sum(dist[tour[i], tour[i+1]] for i in range(len(tour)-1))

def random_2opt_move(tour):
    """Generate a random 2-opt neighbor."""
    n = len(tour) - 1
    i = random.randint(1, n - 2)
    j = random.randint(i + 1, n - 1)
    new_tour = tour[:]
    new_tour[i:j+1] = reversed(new_tour[i:j+1])
    return new_tour

def simulated_annealing(dist,
                        T0=1000.0, Tmin=1e-3,
                        alpha=0.999,
                        max_iters=200000,
                        seed=None):
    if seed is not None:
        np.random.seed(seed)
        random.seed(seed)

    n = dist.shape[0]
    # initial tour: random
    tour = list(range(n))
    random.shuffle(tour)
    tour.append(tour[0])

    L = tour_length(tour, dist)
    best_tour = tour[:]
    best_L = L

    T = T0
    history = []

    start_time = time.time()
    for k in range(max_iters):
        new_tour = random_2opt_move(tour)
        new_L = tour_length(new_tour, dist)
        delta = new_L - L

        if delta < 0:
            accept = True
        else:
            accept = random.random() < math.exp(-delta / T)

        if accept:
            tour = new_tour
            L = new_L
            if L < best_L:
                best_L = L
                best_tour = tour[:]

        history.append(best_L)

        T *= alpha
        if T < Tmin:
            break

    runtime = time.time() - start_time
    return best_tour, best_L, history, runtime
