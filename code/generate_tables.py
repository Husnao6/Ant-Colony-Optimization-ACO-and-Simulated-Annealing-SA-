import pandas as pd
import glob
import os

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# The parent directory (where results/ folder is)
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

def ensure_dirs():
    os.makedirs(os.path.join(PROJECT_ROOT, "results/tables"), exist_ok=True)

def main():
    ensure_dirs()

    summary_rows = []

    aco_paths = sorted(glob.glob(os.path.join(PROJECT_ROOT, "results/raw_csv/aco_results_n*.csv")))
    sa_paths = sorted(glob.glob(os.path.join(PROJECT_ROOT, "results/raw_csv/sa_results_n*.csv")))

    for aco_csv, sa_csv in zip(aco_paths, sa_paths):
        df_aco = pd.read_csv(aco_csv)
        df_sa = pd.read_csv(sa_csv)

        n = df_aco["n"].iloc[0]
        optimal = df_aco["optimal"].iloc[0]

        aco_mean = df_aco["best_length"].mean()
        aco_std = df_aco["best_length"].std()

        sa_mean = df_sa["best_length"].mean()
        sa_std = df_sa["best_length"].std()

        aco_ratio = aco_mean / optimal if optimal > 0 else None
        sa_ratio = sa_mean / optimal if optimal > 0 else None

        summary_rows.append([
            n, optimal,
            aco_mean, aco_std,
            sa_mean, sa_std,
            aco_ratio, sa_ratio
        ])

    summary_df = pd.DataFrame(summary_rows, columns=[
        "n", "optimal",
        "aco_mean", "aco_std",
        "sa_mean", "sa_std",
        "aco_ratio", "sa_ratio"
    ])

    summary_df.to_csv(os.path.join(PROJECT_ROOT, "results/tables/summary_table.csv"), index=False)
    print("Summary saved to results/tables/summary_table.csv")

if __name__ == "__main__":
    main()
