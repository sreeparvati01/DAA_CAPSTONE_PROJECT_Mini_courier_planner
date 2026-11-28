
from src.validation import (
    validate_parcels,
    validate_capacity,
    validate_roads
)

try:
    parcels = validate_parcels("datasets/parcels.csv")
    roads = validate_roads("datasets/roads.csv")

    validate_capacity(25)

    print("DATA VALIDATION SUCCESSFUL")
    print("--------------------------")
    print("Total valid parcels:", len(parcels))
    print("Total valid roads:", len(roads))
    print("Vehicle capacity: 25 kg")
    print("All datasets passed validation.")

except (ValueError, TypeError, FileNotFoundError) as error:
    print("VALIDATION ERROR:", error)

from src.validation import (
    validate_parcels,
    validate_capacity,
    validate_roads
)

try:
    parcels = validate_parcels("datasets/parcels.csv")
    roads = validate_roads("datasets/roads.csv")

    validate_capacity(25)

    print("DATA VALIDATION SUCCESSFUL")
    print("--------------------------")
    print("Total valid parcels:", len(parcels))
    print("Total valid roads:", len(roads))
    print("Vehicle capacity: 25 kg")
    print("All datasets passed validation.")

except (ValueError, TypeError, FileNotFoundError) as error:
    print("VALIDATION ERROR:", error)
