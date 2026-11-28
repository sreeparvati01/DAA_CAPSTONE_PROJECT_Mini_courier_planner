
import csv

from src.dijkstra import dijkstra
from src.tsp import nearest_neighbor_tsp

# Build the road network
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

# Calculate shortest distances between every pair of locations
distance_matrix = {}

for node in graph:
    distances, _ = dijkstra(graph, node)
    distance_matrix[node] = distances

# Find the delivery route
route, total_distance = nearest_neighbor_tsp(
    distance_matrix, "D0"
)

print("NEAREST-NEIGHBOUR TSP DELIVERY ROUTE")
print("-----------------------------------")

print("Route:", " -> ".join(route))
print("Total Route Distance:", total_distance, "km")
print("Total Destinations Visited:", len(route) - 2)
