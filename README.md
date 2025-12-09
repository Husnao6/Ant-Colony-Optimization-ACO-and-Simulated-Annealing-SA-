# CMP3005 - Traveling Salesman Problem (TSP) Solvers

A comprehensive comparative study of metaheuristic algorithms for solving the Traveling Salesman Problem (TSP). This project implements and benchmarks **Ant Colony Optimization (ACO)** and **Simulated Annealing (SA)** against optimal solutions computed using the **Held-Karp algorithm**.

## Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Algorithms](#algorithms)
- [Results](#results)
- [File Descriptions](#file-descriptions)
- [Performance Metrics](#performance-metrics)

## Overview

This project evaluates the effectiveness of two popular metaheuristic algorithms for solving the TSP across problem instances of varying sizes (10 to 200 cities). The study compares solution quality, approximation ratios, and computational efficiency to understand the trade-offs between these approaches.

**Key Objectives:**
- Implement ACO and SA algorithms for TSP
- Generate random TSP instances with known optimal solutions (for small n)
- Conduct extensive empirical evaluation across multiple problem sizes
- Visualize and analyze performance metrics
- Generate comparative summary statistics

## Project Structure

```
CMP3005 - Term Project/
├── README.md                    # This file
├── code/
│   ├── aco.py                  # Ant Colony Optimization implementation
│   ├── sa.py                   # Simulated Annealing implementation
│   ├── held_karp.py            # Held-Karp algorithm (optimal solution for small n)
│   ├── instance_generation.py  # TSP instance generation utilities
│   ├── run_experiments.py       # Main experiment orchestration script
│   ├── generate_tables.py       # Summary statistics generation
│   ├── plot_results.py          # Visualization of results
│   ├── utils.py                # Helper functions
│   └── __pycache__/            # Python cache files
└── results/
    ├── raw_csv/                # Raw experimental results
    │   ├── aco_results_n*.csv   # ACO results for each problem size
    │   └── sa_results_n*.csv    # SA results for each problem size
    ├── plots/                  # Generated visualizations
    │   ├── length_vs_n.png      # Solution quality comparison
    │   └── approx_ratio_small_n.png  # Approximation ratios for small instances
    └── tables/
        └── summary_table.csv    # Aggregate statistics
```

## Features

- **Multiple Algorithms**: ACO and SA implementations with customizable parameters
- **Optimal Benchmark**: Held-Karp algorithm for computing optimal TSP solutions (up to n=14)
- **Local Search**: 2-opt local search enhancement for improved solution quality
- **Reproducible Research**: Seed-controlled randomization for consistent results
- **Comprehensive Evaluation**: 10 independent runs per configuration
- **Automated Analysis**: Generates tables and visualizations from raw results
- **Scalability**: Tests on problem sizes from 10 to 200 cities

## Installation

### Prerequisites
- Python 3.7+
- pip or conda

### Setup

1. **Clone or extract the project**
   ```bash
   cd "CMP3005 - Term Project"
   ```

2. **Install dependencies**
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

## Usage

### Run Full Experiment

Execute all experiments and generate results:
```bash
cd code
python run_experiments.py
```

This will:
- Generate TSP instances for sizes [10, 12, 14, 20, 50, 100, 200]
- Run ACO and SA with 10 trials each
- Compute optimal solutions for n ≤ 14
- Save raw results to `results/raw_csv/`

### Generate Summary Tables

Create aggregate statistics:
```bash
python generate_tables.py
```

Output: `results/tables/summary_table.csv`

### Generate Visualizations

Create plots comparing algorithm performance:
```bash
python plot_results.py
```

Outputs:
- `results/plots/length_vs_n.png` - Solution quality vs problem size
- `results/plots/approx_ratio_small_n.png` - Approximation ratio for small instances

## Algorithms

### Ant Colony Optimization (ACO)

A nature-inspired metaheuristic that simulates pheromone-based communication of ants.

**Key Parameters:**
- `n_ants`: Number of artificial ants (default: n)
- `n_iters`: Number of iterations (default: 200)
- `alpha`: Pheromone importance weight (default: 1)
- `beta`: Heuristic information weight (default: 5)
- `rho`: Pheromone evaporation rate (default: 0.5)
- `use_2opt`: Enable 2-opt local search (default: True)

**Process:**
1. Initialize pheromone trails uniformly
2. For each iteration:
   - Each ant constructs a tour using probabilistic decisions
   - Update pheromone based on tour quality
   - Apply 2-opt local search (optional)
3. Return best tour found

### Simulated Annealing (SA)

A probabilistic metaheuristic inspired by the physical annealing process.

**Key Parameters:**
- `T0`: Initial temperature (default: 2000)
- `Tmin`: Minimum temperature threshold (default: 1e-3)
- `alpha`: Cooling rate (default: 0.999)
- `max_iters`: Maximum iterations (default: 200000)

**Process:**
1. Start with random tour at high temperature
2. Iteratively apply 2-opt moves
3. Accept improvements always; accept worse moves with decreasing probability
4. Cool temperature gradually
5. Return best tour found

### Held-Karp Algorithm

Dynamic programming algorithm for computing optimal TSP solutions (exponential time complexity).

**Complexity:** O(n² × 2ⁿ) - Practical only for n ≤ 15

## Results

### Summary Statistics Table

The `summary_table.csv` contains:
- **n**: Problem size (number of cities)
- **optimal**: Optimal tour length (if computed)
- **aco_mean/std**: ACO average and standard deviation
- **sa_mean/std**: SA average and standard deviation
- **aco_ratio/sa_ratio**: Approximation ratios (solution / optimal)

### Key Findings

**Small Instances (n ≤ 14):**
- Both algorithms achieve near-optimal solutions
- Approximation ratios very close to 1.0

**Larger Instances (n ≥ 20):**
- ACO generally produces better solutions
- SA trades solution quality for speed
- Both scale to 200 cities within reasonable time

## File Descriptions

| File | Purpose |
|------|---------|
| `aco.py` | Ant Colony Optimization class and utilities |
| `sa.py` | Simulated Annealing implementation |
| `held_karp.py` | Dynamic programming solver for optimal solutions |
| `instance_generation.py` | Generate random TSP instances |
| `run_experiments.py` | Orchestrate all experiments |
| `generate_tables.py` | Process results into summary tables |
| `plot_results.py` | Create visualizations |
| `utils.py` | Helper functions (CSV saving, etc.) |

## Performance Metrics

### Approximation Ratio
$$\text{Ratio} = \frac{\text{Algorithm Solution}}{\text{Optimal Solution}}$$

- **Ratio = 1.0**: Optimal solution found
- **Ratio > 1.0**: Solution is suboptimal
- Lower ratios indicate better performance

### Solution Quality
Measured by average tour length across 10 independent runs.

### Computational Time
Both algorithms typically complete in seconds for n ≤ 200.

## Customization

### Modify Algorithm Parameters

Edit `run_experiments.py`:

```python
# ACO parameters
aco = AntColony(dist, n_ants=n, n_iters=200, alpha=1, beta=5, 
                rho=0.5, use_2opt=True, seed=seed)

# SA parameters
_, best_len_sa, _, runtime_sa = simulated_annealing(dist, T0=2000, 
                                                     alpha=0.999, 
                                                     max_iters=200000, 
                                                     seed=seed)
```

### Add Problem Sizes

Modify `INSTANCE_SIZES` in `run_experiments.py`:

```python
INSTANCE_SIZES = [10, 12, 14, 20, 50, 100, 200]  # Adjust as needed
```

## Notes

- Small instances (n ≤ 14) compute optimal solutions for comparison
- Results are sensitive to random seeds; multiple runs provide stability
- 2-opt local search significantly improves solution quality for both algorithms
- ACO works better with tuned parameters; default values are starting points

---

**Last Updated:** December 2025
