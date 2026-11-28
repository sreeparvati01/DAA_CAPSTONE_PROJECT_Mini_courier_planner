
def parcel_sort_key(parcel):
    """
    Sorting order:
    1. Higher priority first
    2. Earlier deadline first
    3. Higher value-to-weight ratio first
    """

    value_per_kg = parcel["value"] / parcel["weight"]

    return (
        -parcel["priority"],
        parcel["deadline"],
        -value_per_kg
    )


def merge_sort(parcels):
    """
    Sort parcels using Merge Sort (Divide and Conquer).
    """

    # Base condition
    if len(parcels) <= 1:
        return parcels.copy()

    # Divide the list into two halves
    mid = len(parcels) // 2

    left_half = merge_sort(parcels[:mid])
    right_half = merge_sort(parcels[mid:])

    # Merge both sorted halves
    return merge(left_half, right_half)


def merge(left, right):
    """
    Merge two sorted lists into one sorted list.
    """

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if parcel_sort_key(left[i]) <= parcel_sort_key(right[j]):
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result
