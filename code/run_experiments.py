import numpy as np
import time
from instance_generation import generate_uniform_instance, euclidean_distance_matrix
from held_karp import held_karp
from aco import AntColony
from sa import simulated_annealing
from utils import save_csv
import os

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Parent directory (where 'results' folder should be)
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)

INSTANCE_SIZES = [10, 12, 14, 20, 50, 100, 200]

def ensure_dirs():
    results_dir = os.path.join(PROJECT_DIR, "results")
    os.makedirs(os.path.join(results_dir, "raw_csv"), exist_ok=True)
    os.makedirs(os.path.join(results_dir, "tables"), exist_ok=True)
    os.makedirs(os.path.join(results_dir, "plots"), exist_ok=True)
    return results_dir

def run():
    results_dir = ensure_dirs()

    for n in INSTANCE_SIZES:
        coords = generate_uniform_instance(n)
        dist = euclidean_distance_matrix(coords)

        opt = None
        if n <= 14:
            print(f"Computing optimal for n={n}...")
            opt = held_karp(dist)

        # run 10 trials
        aco_rows = []
        sa_rows = []

        for seed in range(10):
            print(f"Running ACO n={n}, seed={seed}...")
            aco = AntColony(dist, n_ants=n, n_iters=200, alpha=1, beta=5, rho=0.5,
                            use_2opt=True, seed=seed)
            _, best_len_aco, _ = aco.run()

            aco_rows.append([n, seed, best_len_aco, opt])

            print(f"Running SA n={n}, seed={seed}...")
            _, best_len_sa, _, runtime_sa = simulated_annealing(dist,
                                                                T0=2000,
                                                                alpha=0.999,
                                                                max_iters=200000,
                                                                seed=seed)

            sa_rows.append([n, seed, best_len_sa, opt])

        save_csv(os.path.join(results_dir, "raw_csv", f"aco_results_n{n}.csv"),
                 aco_rows,
                 ["n", "seed", "best_length", "optimal"])

        save_csv(os.path.join(results_dir, "raw_csv", f"sa_results_n{n}.csv"),
                 sa_rows,
                 ["n", "seed", "best_length", "optimal"])

if __name__ == "__main__":
    run()
