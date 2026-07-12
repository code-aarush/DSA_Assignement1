import csv
from pathlib import Path
import matplotlib.pyplot as plt

# ----------------------------
# Project Paths
# ----------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RESULTS_DIR = PROJECT_ROOT / "results"

RESULT_FILES = {
    "C++": RESULTS_DIR / "cpp_results.csv",
    "Java": RESULTS_DIR / "java_results.csv",
    "Python": RESULTS_DIR / "python_results.csv"
}

GRAPHS_DIR = PROJECT_ROOT / "graphs"
GRAPHS_DIR.mkdir(exist_ok=True)

# ----------------------------
# Read CSV
# ----------------------------

def load_results(csv_path):
    data = {}

    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            algorithm = row["Algorithm"]
            size = int(row["Size"])
            time = float(row["ExecutionTime(ms)"])

            if algorithm not in data:
                data[algorithm] = []

            data[algorithm].append((size, time))

    # Sort points by input size
    for algo in data:
        data[algo].sort(key=lambda x: x[0])

    return data


# ----------------------------
# Generate Graph
# ----------------------------

def generate_graph(language, csv_file):

    benchmark_data = load_results(csv_file)

    plt.figure(figsize=(10, 6))

    for algorithm, values in benchmark_data.items():

        sizes = [x[0] for x in values]
        timings = [x[1] for x in values]

        plt.plot(
            sizes,
            timings,
            marker="o",
            linewidth=2,
            label=algorithm
        )

    plt.xscale("log")

    plt.title(f"{language} Sorting Algorithm Performance")

    plt.xlabel("Input Size")
    plt.ylabel("Execution Time (ms)")

    plt.xticks(
        [10, 100, 1000, 10000, 100000],
        ["10", "100", "1000", "10000", "100000"]
    )

    plt.grid(True, linestyle="--", alpha=0.5)

    plt.legend()

    plt.tight_layout()

    output_file = GRAPHS_DIR / f"{language.lower().replace('+', 'p')}_performance.png"

    plt.savefig(output_file, dpi=300)

    plt.close()

    print(f"Generated {output_file.name}")


# ----------------------------
# Main
# ----------------------------

def main():

    print("Generating benchmark graphs...\n")

    for language, csv_file in RESULT_FILES.items():

        if csv_file.exists():
            generate_graph(language, csv_file)
        else:
            print(f"Missing: {csv_file.name}")

    print("\nDone.")
    print(f"Graphs saved to: {GRAPHS_DIR}")


if __name__ == "__main__":
    main()