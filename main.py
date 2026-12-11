"""Sorting and numeric aggregation helpers."""


def bubble_sort(items):
    """Return a stable ascending sort of the input values.

    The input iterable is copied, so it is not modified.

    Args:
        items: An iterable of mutually comparable values.

    Returns:
        A new list containing the values in ascending order.

    Notes:
        Worst-case time complexity is O(n²); extra space usage is O(n).
        Already sorted input takes O(n) time.
    """
    result = list(items)
    end = len(result) - 1
    while end > 0:
        last_swap = 0
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                last_swap = index
        end = last_swap
    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the input values.

    Args:
        numbers: An iterable of values that support multiplication and addition.

    Returns:
        The sum of each value multiplied by itself.

    The iterable is consumed once and is not materialized into a list.
    """
    return sum(number * number for number in numbers)