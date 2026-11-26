def bubble_sort(values):
    """Return a new list containing values in ascending order.

    Args:
        values: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    # This bubble_sort function has been refactored.

    result = list(values)

    for end in range(len(result) - 1, 0, -1):
        swapped = False

        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True

        if not swapped:
            break

    return result


def sum_of_squares(values):
    """Return the sum of the squares of all values.

    Args:
        values: An iterable of numeric values.

    Returns:
        The sum of each value squared.
    """
    # This sum_of_squares function has been simplified.
    return sum(value * value for value in values)
