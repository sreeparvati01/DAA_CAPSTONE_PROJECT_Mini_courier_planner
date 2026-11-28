
import csv
import matplotlib.pyplot as plt


def load_performance_results(file_path):
    results = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            results.append({
                "algorithm": row["algorithm"],
                "input_size": int(row["input_size"]),
                "runtime_seconds": float(row["runtime_seconds"])
            })

    return results


def plot_comparison(results, algorithms, title, xlabel, filename):
    plt.figure(figsize=(9, 5))

    for algorithm in algorithms:
        selected = [
            row for row in results
            if row["algorithm"] == algorithm
        ]

        selected.sort(key=lambda row: row["input_size"])

        if selected:
            sizes = [row["input_size"] for row in selected]
            times = [row["runtime_seconds"] for row in selected]

            plt.plot(
                sizes,
                times,
                marker="o",
                label=algorithm
            )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Average Execution Time (seconds)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"images/{filename}", dpi=300)
    plt.close()

    print(f"Generated: images/{filename}")


def plot_route_comparison(results):
    algorithms = [
        "Nearest Neighbour TSP",
        "2-Opt Optimization"
    ]

    selected = [
        row for row in results
        if row["algorithm"] in algorithms
    ]

    names = [row["algorithm"] for row in selected]
    times = [row["runtime_seconds"] for row in selected]

    plt.figure(figsize=(9, 5))
    plt.bar(names, times)

    plt.title("Route Algorithm Runtime Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("Average Execution Time (seconds)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("images/route_comparison.png", dpi=300)
    plt.close()

    print("Generated: images/route_comparison.png")


if __name__ == "__main__":

    results = load_performance_results(
        "performance_results.csv"
    )

    # Graph 1: Sorting algorithms
    plot_comparison(
        results,
        ["Merge Sort", "Python Built-in Sort"],
        "Sorting Algorithm Performance Comparison",
        "Number of Parcels",
        "sorting_comparison.png"
    )

    # Graph 2: Route algorithms
    plot_route_comparison(results)

    # Graph 3: Knapsack
    plot_comparison(
        results,
        ["0/1 Knapsack DP"],
        "0/1 Knapsack DP Performance",
        "Number of Parcels",
        "knapsack_performance.png"
    )

    # Graph 4: Dijkstra
    plot_comparison(
        results,
        ["Dijkstra"],
        "Dijkstra Algorithm Performance",
        "Number of Graph Vertices",
        "dijkstra_performance.png"
    )

    print("\nALL PERFORMANCE GRAPHS GENERATED SUCCESSFULLY!")
