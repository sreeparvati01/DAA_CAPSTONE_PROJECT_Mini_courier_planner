
import csv

from src.dijkstra import dijkstra
from src.tsp import nearest_neighbor_tsp
from src.optimization import two_opt

# Build graph from roads dataset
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

# Create all-pairs shortest distance matrix
distance_matrix = {}

for node in graph:
    distances, _ = dijkstra(graph, node)
    distance_matrix[node] = distances

# Generate initial route
initial_route, initial_distance = nearest_neighbor_tsp(
    distance_matrix, "D0"
)

# Improve route using 2-Opt
optimized_route, optimized_distance = two_opt(
    initial_route, distance_matrix
)

print("ROUTE OPTIMIZATION RESULTS")
print("--------------------------")

print("Initial Route:", " -> ".join(initial_route))
print("Initial Distance:", initial_distance, "km")

print("\nOptimized Route:", " -> ".join(optimized_route))
print("Optimized Distance:", optimized_distance, "km")

improvement = initial_distance - optimized_distance

print("\nDistance Saved:", improvement, "km")

if initial_distance > 0:
    percentage = (improvement / initial_distance) * 100
    print(f"Improvement: {percentage:.2f}%")
