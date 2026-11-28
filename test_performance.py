
import csv

from src.dijkstra import dijkstra

from src.performance import (
    benchmark_sorting,
    benchmark_route_algorithms,
    benchmark_knapsack,
    benchmark_dijkstra,
    save_results
)


# Build road network
graph = {}

with open("datasets/roads.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        source = row["from"]
        destination = row["to"]
        distance = int(row["distance"])

        graph.setdefault(source, {})
        graph.setdefault(destination, {})

        graph[source][destination] = distance
        graph[destination][source] = distance


# Build distance matrix
distance_matrix = {}

for node in graph:
    distances, _ = dijkstra(graph, node)
    distance_matrix[node] = distances


print("STARTING PERFORMANCE TESTING...")
print("--------------------------------")


# Run all benchmarks
sorting_results = benchmark_sorting()

route_results = benchmark_route_algorithms(
    distance_matrix
)

knapsack_results = benchmark_knapsack()

dijkstra_results = benchmark_dijkstra()


# Combine results
all_results = (
    sorting_results
    + route_results
    + knapsack_results
    + dijkstra_results
)


# Save results
save_results(
    all_results,
    "performance_results.csv"
)


# Display results
print("\nPERFORMANCE TESTING RESULTS")
print("---------------------------")

for result in all_results:
    print(
        f"{result['algorithm']} | "
        f"Input Size: {result['input_size']} | "
        f"Average Runtime: "
        f"{result['runtime_seconds']:.8f} seconds"
    )

print("\nTotal Benchmark Records:", len(all_results))
print("Results saved to performance_results.csv")
print("\nPERFORMANCE TESTING COMPLETED!")
