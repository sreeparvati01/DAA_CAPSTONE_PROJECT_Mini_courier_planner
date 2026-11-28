
def nearest_neighbor_tsp(distance_matrix, start):
    unvisited = set(distance_matrix.keys())
    unvisited.remove(start)

    route = [start]
    total_distance = 0
    current = start

    while unvisited:
        nearest = min(
            unvisited,
            key=lambda node: distance_matrix[current][node]
        )

        distance = distance_matrix[current][nearest]

        if distance == float("inf"):
            raise ValueError("Some destinations are unreachable.")

        total_distance += distance
        route.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    # Return to the starting depot
    return_distance = distance_matrix[current][start]

    if return_distance == float("inf"):
        raise ValueError("Cannot return to the depot.")

    total_distance += return_distance
    route.append(start)

    return route, total_distance
