
import csv

from src.sorting import merge_sort
from src.knapsack import knapsack
from src.dijkstra import dijkstra
from src.tsp import nearest_neighbor_tsp
from src.optimization import two_opt


# ==========================================
# MINI COURIER PLANNER
# Intelligent Delivery Optimization System
# ==========================================

PARCEL_FILE = "datasets/parcels.csv"
ROAD_FILE = "datasets/roads.csv"

VEHICLE_CAPACITY = 25
DEPOT = "D0"


# ------------------------------------------
# 1. LOAD AND VALIDATE INPUT DATA
# ------------------------------------------

def load_parcels(file_path):
    parcels = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "parcel_id", "destination", "weight",
            "value", "priority", "deadline"
        }

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Invalid parcel CSV columns.")

        for row in reader:
            parcel = {
                "parcel_id": row["parcel_id"],
                "destination": row["destination"],
                "weight": int(row["weight"]),
                "value": int(row["value"]),
                "priority": int(row["priority"]),
                "deadline": row["deadline"]
            }

            if (
                not parcel["parcel_id"]
                or not parcel["destination"]
                or parcel["weight"] <= 0
                or parcel["value"] < 0
                or not 1 <= parcel["priority"] <= 5
            ):
                raise ValueError(
                    f"Invalid parcel record: {parcel}"
                )

            parcels.append(parcel)

    if not parcels:
        raise ValueError("No parcel records found.")

    return parcels


def load_roads(file_path):
    roads = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = {"from", "to", "distance"}

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Invalid road CSV columns.")

        for row in reader:
            source = row["from"]
            destination = row["to"]
            distance = int(row["distance"])

            if (
                not source
                or not destination
                or source == destination
                or distance <= 0
            ):
                raise ValueError(f"Invalid road record: {row}")

            roads.append({
                "from": source,
                "to": destination,
                "distance": distance
            })

    if not roads:
        raise ValueError("No road connections found.")

    return roads


# ------------------------------------------
# 2. BUILD ROAD NETWORK
# ------------------------------------------

def build_graph(roads):
    graph = {}

    for road in roads:
        source = road["from"]
        destination = road["to"]
        distance = road["distance"]

        graph.setdefault(source, {})
        graph.setdefault(destination, {})

        graph[source][destination] = distance
        graph[destination][source] = distance

    return graph


# ------------------------------------------
# 3. BUILD ALL-PAIRS DISTANCE MATRIX
# ------------------------------------------

def build_distance_matrix(graph):
    distance_matrix = {}

    for node in graph:
        distances, _ = dijkstra(graph, node)
        distance_matrix[node] = distances

    return distance_matrix


# ------------------------------------------
# 4. MAIN PLANNING WORKFLOW
# ------------------------------------------

def run_planner():

    print("=" * 55)
    print("             MINI COURIER PLANNER")
    print("       Intelligent Delivery Optimization System")
    print("=" * 55)

    # Load datasets
    parcels = load_parcels(PARCEL_FILE)
    roads = load_roads(ROAD_FILE)

    if VEHICLE_CAPACITY <= 0:
        raise ValueError("Vehicle capacity must be positive.")

    print("\n[1] VALIDATING INPUT DATA")
    print(f"Parcel records: {len(parcels)}")
    print(f"Road connections: {len(roads)}")
    print(f"Vehicle capacity: {VEHICLE_CAPACITY} kg")

    # Parcel prioritization
    print("\n[2] PARCEL PRIORITIZATION")

    sorted_parcels = merge_sort(parcels)

    for parcel in sorted_parcels:
        print(
            f"{parcel['parcel_id']} | "
            f"Destination: {parcel['destination']} | "
            f"Priority: {parcel['priority']}"
        )

    # Knapsack optimization
    print("\n[3] VEHICLE CAPACITY OPTIMIZATION")

    selected_parcels, maximum_value, dp_table = knapsack(
        sorted_parcels,
        VEHICLE_CAPACITY
    )

    total_weight = sum(
        parcel["weight"] for parcel in selected_parcels
    )

    remaining_capacity = VEHICLE_CAPACITY - total_weight

    print("Selected Parcels:")

    for parcel in selected_parcels:
        print(
            f"{parcel['parcel_id']} | "
            f"Weight: {parcel['weight']} kg | "
            f"Value: {parcel['value']}"
        )

    print(f"Total Selected Weight: {total_weight} kg")
    print(f"Remaining Capacity: {remaining_capacity} kg")
    print(f"Maximum Total Value: {maximum_value}")

    # Build graph
    print("\n[4] ROAD NETWORK ANALYSIS")

    graph = build_graph(roads)
    distance_matrix = build_distance_matrix(graph)

    if DEPOT not in graph:
        raise ValueError("Depot is missing from the road network.")

    # Shortest paths
    print("\n[5] SHORTEST PATHS FROM DEPOT")

    depot_distances, _ = dijkstra(graph, DEPOT)

    for location in sorted(depot_distances):
        print(f"{location} : {depot_distances[location]} km")

    # Find selected delivery destinations
    delivery_locations = {
        parcel["destination"]
        for parcel in selected_parcels
    }

    delivery_locations.discard(DEPOT)

    required_nodes = {DEPOT} | delivery_locations

    for node in required_nodes:
        if node not in distance_matrix[DEPOT]:
            raise ValueError(
                f"Delivery location {node} is unreachable from depot."
            )

    # Create distance matrix for selected delivery locations
    route_matrix = {
        node: {
            other: distance_matrix[node][other]
            for other in required_nodes
        }
        for node in required_nodes
    }

    # Nearest Neighbour TSP
    print("\n[6] INITIAL DELIVERY ROUTE")

    initial_route, initial_distance = nearest_neighbor_tsp(
        route_matrix,
        DEPOT
    )

    print("Route:", " -> ".join(initial_route))
    print(f"Distance: {initial_distance} km")

    # 2-Opt optimization
    print("\n[7] 2-OPT ROUTE OPTIMIZATION")

    optimized_route, optimized_distance = two_opt(
        initial_route,
        route_matrix
    )

    distance_saved = initial_distance - optimized_distance

    print("Optimized Route:", " -> ".join(optimized_route))
    print(f"Optimized Distance: {optimized_distance} km")
    print(f"Distance Saved: {distance_saved} km")

    # Final delivery summary
    print("\n" + "=" * 55)
    print("                 DELIVERY SUMMARY")
    print("=" * 55)

    print(f"Total Parcels Available: {len(parcels)}")
    print(f"Parcels Selected: {len(selected_parcels)}")
    print(f"Total Delivery Locations: {len(delivery_locations)}")
    print(f"Vehicle Capacity: {VEHICLE_CAPACITY} kg")
    print(f"Vehicle Load: {total_weight} kg")
    print(f"Final Route Distance: {optimized_distance} km")
    print("Final Delivery Route:", " -> ".join(optimized_route))

    print("\nCOURIER PLANNING COMPLETED SUCCESSFULLY!")


# ------------------------------------------
# 5. PROGRAM EXECUTION
# ------------------------------------------

if __name__ == "__main__":

    try:
        run_planner()

    except (ValueError, TypeError, FileNotFoundError) as error:
        print("\nPLANNER ERROR:", error)

