import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os
import numpy as np

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# The parent directory (where results/ folder is)
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

sns.set(style="whitegrid")

def ensure_dirs():
    os.makedirs(os.path.join(PROJECT_ROOT, "results/plots"), exist_ok=True)
    os.makedirs(os.path.join(PROJECT_ROOT, "results/tables"), exist_ok=True)

def load_results(algorithm):
    """Load all CSVs for one algorithm."""
    data = []
    pattern = os.path.join(PROJECT_ROOT, f"results/raw_csv/{algorithm}_results_n*.csv")
    for path in sorted(glob.glob(pattern)):
        df = pd.read_csv(path)
        data.append(df)
    return data

def plot_best_length_vs_n(aco_data, sa_data):
    sizes = []
    aco_means = []
    sa_means = []

    for df in aco_data:
        n = df["n"].iloc[0]
        sizes.append(n)
        aco_means.append(df["best_length"].mean())

    for df in sa_data:
        sa_means.append(df["best_length"].mean())

    plt.figure(figsize=(8,6))
    plt.plot(sizes, aco_means, marker='o', label="ACO")
    plt.plot(sizes, sa_means, marker='s', label="SA")
    plt.xlabel("Number of cities (n)")
    plt.ylabel("Best Tour Length (avg over 10 runs)")
    plt.title("Best Tour Length vs n")
    plt.legend()
    plt.savefig(os.path.join(PROJECT_ROOT, "results/plots/length_vs_n.png"))
    plt.close()


def plot_approx_ratio_small(aco_data, sa_data):
    small_ns = []
    aco_ratios = []
    sa_ratios = []

    for df in aco_data:
        n = df["n"].iloc[0]
        if n > 14:
            continue
        small_ns.append(n)

        optimal = df["optimal"].iloc[0]
        aco_ratios.append(df["best_length"].mean() / optimal)

    for df in sa_data:
        n = df["n"].iloc[0]
        if n > 14:
            continue
        optimal = df["optimal"].iloc[0]
        sa_ratios.append(df["best_length"].mean() / optimal)

    plt.figure(figsize=(8,6))
    plt.plot(small_ns, aco_ratios, marker='o', label="ACO Ratio")
    plt.plot(small_ns, sa_ratios, marker='s', label="SA Ratio")
    plt.xlabel("n (small instances)")
    plt.ylabel("Approximation Ratio")
    plt.title("Approximation Ratio vs n (small instances)")
    plt.legend()
    plt.savefig(os.path.join(PROJECT_ROOT, "results/plots/approx_ratio_small_n.png"))
    plt.close()


def main():
    ensure_dirs()
    print("Loading ACO results...")
    aco_data = load_results("aco")
    print(f"Loaded {len(aco_data)} ACO files")
    
    print("Loading SA results...")
    sa_data = load_results("sa")
    print(f"Loaded {len(sa_data)} SA files")

    print("Plotting best length vs n...")
    plot_best_length_vs_n(aco_data, sa_data)
    
    print("Plotting approximation ratio for small n...")
    plot_approx_ratio_small(aco_data, sa_data)

    print("All plots generated in results/plots/")

if __name__ == "__main__":
    main()
