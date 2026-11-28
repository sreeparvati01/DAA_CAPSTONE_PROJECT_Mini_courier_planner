
import csv
from src.sorting import merge_sort

# Read parcel dataset
with open("datasets/parcels.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    parcels = []

    for row in reader:
        row["weight"] = int(row["weight"])
        row["value"] = int(row["value"])
        row["priority"] = int(row["priority"])

        parcels.append(row)

# Apply Merge Sort
sorted_parcels = merge_sort(parcels)

# Display sorted results
print("\n========== PARCEL PRIORITIZATION ==========")

print(f"{'ID':<10}{'Priority':<12}{'Deadline':<15}{'Value/kg'}")

for parcel in sorted_parcels:
    ratio = parcel["value"] / parcel["weight"]

    print(
        f"{parcel['parcel_id']:<10}"
        f"{parcel['priority']:<12}"
        f"{parcel['deadline']:<15}"
        f"{ratio:.2f}"
    )

print("\nTotal parcels sorted:", len(sorted_parcels))
