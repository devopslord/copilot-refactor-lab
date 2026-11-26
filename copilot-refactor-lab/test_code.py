import pytest
from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_numbers():
    assert bubble_sort([3, 1, 4, 2]) == [1, 2, 3, 4]


def test_bubble_sort_returns_new_list():
    values = [3, 1, 2]
    assert bubble_sort(values) == [1, 2, 3]
    assert values == [3, 1, 2]


def test_bubble_sort_handles_empty_list():
    assert bubble_sort([]) == []


def test_bubble_sort_handles_already_sorted_list():
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]


def test_sum_of_squares():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_handles_empty_iterable():
    assert sum_of_squares([]) == 0