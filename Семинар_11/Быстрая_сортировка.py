def quicksort(values):
    if len(values) < 2:
        return list(values)
    pivot = values[len(values) // 2]
    left = [value for value in values if value < pivot]
    middle = [value for value in values if value == pivot]
    right = [value for value in values if value > pivot]
    return quicksort(left) + middle + quicksort(right)
