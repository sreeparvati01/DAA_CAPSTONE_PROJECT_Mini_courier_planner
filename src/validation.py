
import csv
import os


def validate_parcels(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Parcel dataset not found: {file_path}"
        )

    required_columns = {
        "parcel_id",
        "destination",
        "weight",
        "value",
        "priority",
        "deadline"
    }

    parcels = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("Parcel dataset is empty.")

        missing = required_columns - set(reader.fieldnames)

        if missing:
            raise ValueError(
                f"Missing parcel columns: {missing}"
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                weight = int(row["weight"])
                value = int(row["value"])
                priority = int(row["priority"])

                if not row["parcel_id"].strip():
                    raise ValueError("Parcel ID cannot be empty.")

                if not row["destination"].strip():
                    raise ValueError("Destination cannot be empty.")

                if weight <= 0:
                    raise ValueError("Weight must be positive.")

                if value < 0:
                    raise ValueError("Value cannot be negative.")

                if not 1 <= priority <= 5:
                    raise ValueError(
                        "Priority must be between 1 and 5."
                    )

                row["weight"] = weight
                row["value"] = value
                row["priority"] = priority

                parcels.append(row)

            except (ValueError, TypeError) as error:
                raise ValueError(
                    f"Invalid parcel data at row {row_number}: {error}"
                )

    return parcels


def validate_capacity(capacity):
    if not isinstance(capacity, (int, float)):
        raise TypeError("Vehicle capacity must be numeric.")

    if capacity <= 0:
        raise ValueError(
            "Vehicle capacity must be greater than zero."
        )

    return True


def validate_roads(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Road dataset not found: {file_path}"
        )

    roads = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = {"from", "to", "distance"}

        if not reader.fieldnames:
            raise ValueError("Road dataset is empty.")

        missing = required_columns - set(reader.fieldnames)

        if missing:
            raise ValueError(
                f"Missing road columns: {missing}"
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                source = row["from"].strip()
                destination = row["to"].strip()
                distance = int(row["distance"])

                if not source or not destination:
                    raise ValueError(
                        "Road locations cannot be empty."
                    )

                if source == destination:
                    raise ValueError(
                        "A road cannot connect a location to itself."
                    )

                if distance <= 0:
                    raise ValueError(
                        "Road distance must be positive."
                    )

                roads.append({
                    "from": source,
                    "to": destination,
                    "distance": distance
                })

            except (ValueError, TypeError) as error:
                raise ValueError(
                    f"Invalid road data at row {row_number}: {error}"
                )

    return roads
