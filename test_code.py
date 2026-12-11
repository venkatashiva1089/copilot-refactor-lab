import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 1, 2], [1, 2, 3]),
        ([2, 1, 2, 1], [1, 1, 2, 2]),
    ],
)
def test_bubble_sort_orders_values(items, expected):
    assert bubble_sort(items) == expected


def test_bubble_sort_does_not_modify_input():
    items = [3, 1, 2]

    result = bubble_sort(items)

    assert result == [1, 2, 3]
    assert result is not items
    assert items == [3, 1, 2]


def test_bubble_sort_accepts_an_iterable():
    assert bubble_sort(iter([3, 1, 2])) == [1, 2, 3]


def test_bubble_sort_preserves_the_order_of_equal_values():
    class Item:
        def __init__(self, key, label):
            self.key = key
            self.label = label

        def __gt__(self, other):
            return self.key > other.key

    items = [Item(1, "first"), Item(0, "middle"), Item(1, "last")]

    result = bubble_sort(items)

    assert [item.label for item in result] == ["middle", "first", "last"]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([-2, 3], 13),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_an_iterable():
    assert sum_of_squares(iter([1, 2, 3])) == 14