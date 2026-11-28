
import csv
from src.dijkstra import dijkstra, get_path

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

distances, previous = dijkstra(graph, "D0")

print("SHORTEST DISTANCES FROM DEPOT (D0)")
print("----------------------------------")

for destination in sorted(distances):
    path = get_path(previous, "D0", destination)

    print(
        f"{destination}: {distances[destination]} km | "
        f"Path: {' -> '.join(path)}"
    )
