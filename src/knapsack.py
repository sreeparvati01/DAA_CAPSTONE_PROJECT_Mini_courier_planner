
def knapsack(parcels, capacity):
    """
    Solve the 0/1 Knapsack problem using Dynamic Programming.
    Returns selected parcels, maximum value and DP table.
    """

    n = len(parcels)

    # Create DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for w in range(capacity + 1):

            if weight <= w:

                dp[i][w] = max(
                    dp[i - 1][w],
                    value + dp[i - 1][w - weight]
                )

            else:
                dp[i][w] = dp[i - 1][w]

    # Backtracking to find selected parcels
    selected_parcels = []
    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            selected_parcels.append(parcels[i - 1])

            w -= parcels[i - 1]["weight"]

    selected_parcels.reverse()

    maximum_value = dp[n][capacity]

    return selected_parcels, maximum_value, dp
