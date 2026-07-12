def is_sorted(values):
    return all(values[index] <= values[index + 1] for index in range(len(values) - 1))
