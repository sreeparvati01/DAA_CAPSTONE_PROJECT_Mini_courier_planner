
import csv
from src.sorting import merge_sort
from src.knapsack import knapsack

# Load parcel dataset
with open("datasets/parcels.csv", "r", newline="") as file:

    reader = csv.DictReader(file)
    parcels = []

    for row in reader:
        row["weight"] = int(row["weight"])
        row["value"] = int(row["value"])
        row["priority"] = int(row["priority"])
        parcels.append(row)

# Sort parcels first
sorted_parcels = merge_sort(parcels)

# Vehicle capacity
CAPACITY = 25

# Apply Knapsack
selected, maximum_value, dp = knapsack(
    sorted_parcels, CAPACITY
)

# Display results
print("\n========== OPTIMAL PACKING PLAN ==========")

total_weight = 0

for parcel in selected:

    print(
        f"{parcel['parcel_id']} | "
        f"Weight: {parcel['weight']} kg | "
        f"Value: {parcel['value']}"
    )

    total_weight += parcel["weight"]

print("\n========== FINAL SUMMARY ==========")
print("Vehicle Capacity:", CAPACITY, "kg")
print("Total Weight:", total_weight, "kg")
print("Remaining Capacity:", CAPACITY - total_weight, "kg")
print("Maximum Parcel Value:", maximum_value)

# Display DP table dimensions
print("\nDP Table Dimensions:", len(dp), "x", len(dp[0]))
