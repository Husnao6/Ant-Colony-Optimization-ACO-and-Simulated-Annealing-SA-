import numpy as np
import math
import random
import time
from typing import Tuple, List

def tour_length(tour: List[int], dist: np.ndarray) -> float:
    return sum(dist[tour[i], tour[i+1]] for i in range(len(tour)-1))

def two_opt(tour: List[int], dist: np.ndarray) -> List[int]:
    # Simple 2-opt local search (first improvement)
    improved = True
    n = len(tour) - 1
    while improved:
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a, b = tour[i - 1], tour[i]
                c, d_ = tour[j], tour[(j + 1) % n]
                delta = dist[a, c] + dist[b, d_] - dist[a, b] - dist[c, d_]
                if delta < -1e-12:
                    tour[i:j+1] = reversed(tour[i:j+1])
                    improved = True
                    break
            if improved:
                break
    return tour

class AntColony:
    def __init__(self, dist: np.ndarray,
                 n_ants: int = None, n_iters: int = 200,
                 alpha: float = 1.0, beta: float = 5.0,
                 rho: float = 0.5, Q: float = 1.0,
                 elitist: int = 0, use_2opt: bool = False,
                 seed: int = None):
        if seed is not None:
            random.seed(seed); np.random.seed(seed)
        self.dist = dist
        self.n = dist.shape[0]
        self.n_ants = n_ants if n_ants is not None else max(10, self.n)
        self.n_iters = n_iters
        self.alpha = alpha
        self.beta = beta
        self.rho = rho
        self.Q = Q
        self.elitist = elitist
        self.use_2opt = use_2opt

        # heuristic matrix
        self.eta = np.zeros_like(dist)
        with np.errstate(divide='ignore'):
            self.eta = 1.0 / (dist + np.eye(self.n) * 1e12)

        # initial pheromone
        self.tau0 = 1.0 / (self.n * (np.mean(dist[dist > 0]) + 1e-6))
        self.tau = np.full((self.n, self.n), self.tau0)

    def _choose_next(self, current: int, visited_mask: np.ndarray):
        pher = np.power(self.tau[current], self.alpha)
        heur = np.power(self.eta[current], self.beta)
        prod = pher * heur
        prod = prod * (1 - visited_mask)

        total = prod.sum()
        if total <= 0:
            unvisited = np.where(visited_mask == 0)[0]
            return int(np.random.choice(unvisited))

        probs = prod / total
        r = np.random.rand()
        cum = np.cumsum(probs)
        idx = np.searchsorted(cum, r)
        return int(idx)

    def construct_solution(self):
        tours = []
        lengths = []
        for ant in range(self.n_ants):
            start = np.random.randint(0, self.n)
            tour = [start]
            visited = np.zeros(self.n, dtype=int)
            visited[start] = 1

            while len(tour) < self.n:
                current = tour[-1]
                next_idx = self._choose_next(current, visited)
                if visited[next_idx]:
                    unvisited = np.where(visited == 0)[0]
                    next_idx = int(np.random.choice(unvisited))
                tour.append(int(next_idx))
                visited[next_idx] = 1

            tour.append(tour[0])
            if self.use_2opt:
                tour = two_opt(tour, self.dist)

            length = tour_length(tour, self.dist)
            tours.append(tour)
            lengths.append(length)

        return tours, lengths

    def update_pheromones(self, tours: List[List[int]], lengths: List[float],
                          best_tour: List[int], best_len: float):
        # evaporation
        self.tau *= (1.0 - self.rho)

        # deposits
        for tour, L in zip(tours, lengths):
            delta = self.Q / (L + 1e-9)
            for i in range(len(tour) - 1):
                a, b = tour[i], tour[i+1]
                self.tau[a, b] += delta
                self.tau[b, a] += delta

        # elitist reinforcement
        if self.elitist and best_tour is not None:
            delta = self.elitist * (self.Q / (best_len + 1e-9))
            for i in range(len(best_tour) - 1):
                a, b = best_tour[i], best_tour[i+1]
                self.tau[a, b] += delta
                self.tau[b, a] += delta

    def run(self, verbose: bool = False) -> Tuple[List[int], float, List[float]]:
        best_len = float('inf')
        best_tour = None
        history = []

        for it in range(self.n_iters):
            tours, lengths = self.construct_solution()

            min_idx = int(np.argmin(lengths))
            if lengths[min_idx] < best_len:
                best_len = lengths[min_idx]
                best_tour = tours[min_idx].copy()

            self.update_pheromones(tours, lengths, best_tour, best_len)
            history.append(best_len)

            if verbose and (it % max(1, self.n_iters // 10) == 0):
                print(f"[ACO] iter {it}/{self.n_iters} best = {best_len:.4f}")

        return best_tour, best_len, history
