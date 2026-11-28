
import csv
import random
import time
from statistics import mean

from src.knapsack import knapsack
from src.dijkstra import dijkstra
from src.sorting import merge_sort, parcel_sort_key
from src.tsp import nearest_neighbor_tsp
from src.optimization import two_opt


# --------------------------------
# 1. Measure Average Execution Time
# --------------------------------

def measure_runtime(function, repeats=5):
    times = []

    for _ in range(repeats):
        start_time = time.perf_counter()
        function()
        end_time = time.perf_counter()

        times.append(end_time - start_time)

    return mean(times)


# --------------------------------
# 2. Merge Sort vs Built-in Sort
# --------------------------------

def benchmark_sorting(sizes=(100, 500, 1000, 2000), repeats=5):
    results = []
    random.seed(42)

    for size in sizes:
        parcels = []

        for i in range(size):
            parcels.append({
                "parcel_id": f"P{i}",
                "destination": "A",
                "weight": random.randint(1, 20),
                "value": random.randint(50, 500),
                "priority": random.randint(1, 5),
                "deadline": f"2026-12-{random.randint(1, 28):02d}"
            })

        merge_time = measure_runtime(
            lambda: merge_sort(parcels), repeats
        )

        builtin_time = measure_runtime(
            lambda: sorted(parcels, key=parcel_sort_key), repeats
        )

        results.append({
            "algorithm": "Merge Sort",
            "input_size": size,
            "runtime_seconds": merge_time
        })

        results.append({
            "algorithm": "Python Built-in Sort",
            "input_size": size,
            "runtime_seconds": builtin_time
        })

    return results


# --------------------------------
# 3. Nearest Neighbour vs 2-Opt
# --------------------------------

def benchmark_route_algorithms(
    distance_matrix, start="D0", repeats=5
):
    results = []

    nn_time = measure_runtime(
        lambda: nearest_neighbor_tsp(distance_matrix, start),
        repeats
    )

    route, _ = nearest_neighbor_tsp(distance_matrix, start)

    two_opt_time = measure_runtime(
        lambda: two_opt(route, distance_matrix),
        repeats
    )

    results.append({
        "algorithm": "Nearest Neighbour TSP",
        "input_size": len(distance_matrix),
        "runtime_seconds": nn_time
    })

    results.append({
        "algorithm": "2-Opt Optimization",
        "input_size": len(distance_matrix),
        "runtime_seconds": two_opt_time
    })

    return results


# --------------------------------
# 4. Knapsack DP Benchmark
# --------------------------------

def benchmark_knapsack(
    sizes=(50, 100, 200, 400), repeats=5
):
    results = []
    random.seed(42)

    for size in sizes:
        parcels = []

        for i in range(size):
            parcels.append({
                "parcel_id": f"P{i}",
                "destination": "A",
                "weight": random.randint(1, 20),
                "value": random.randint(50, 500),
                "priority": random.randint(1, 5),
                "deadline": "2026-12-15"
            })

        capacity = size * 5

        runtime = measure_runtime(
            lambda: knapsack(parcels, capacity),
            repeats
        )

        results.append({
            "algorithm": "0/1 Knapsack DP",
            "input_size": size,
            "runtime_seconds": runtime
        })

    return results


# --------------------------------
# 5. Dijkstra Benchmark
# --------------------------------

def benchmark_dijkstra(
    sizes=(20, 40, 80, 120), repeats=5
):
    results = []
    random.seed(42)

    for size in sizes:
        graph = {
            f"N{i}": {} for i in range(size)
        }

        # Create a connected graph
        for i in range(size - 1):
            a = f"N{i}"
            b = f"N{i + 1}"
            weight = random.randint(1, 20)

            graph[a][b] = weight
            graph[b][a] = weight

        # Add additional random edges
        for i in range(size):
            for j in range(i + 2, size):
                if random.random() < 0.04:
                    weight = random.randint(1, 20)

                    graph[f"N{i}"][f"N{j}"] = weight
                    graph[f"N{j}"][f"N{i}"] = weight

        runtime = measure_runtime(
            lambda: dijkstra(graph, "N0"),
            repeats
        )

        results.append({
            "algorithm": "Dijkstra",
            "input_size": size,
            "runtime_seconds": runtime
        })

    return results


# --------------------------------
# 6. Save Results to CSV
# --------------------------------

def save_results(results, file_path):
    if not results:
        raise ValueError("No performance results to save.")

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "algorithm",
                "input_size",
                "runtime_seconds"
            ]
        )

        writer.writeheader()
        writer.writerows(results)
