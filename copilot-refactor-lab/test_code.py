import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
	("items", "expected"),
	[
		([], []),
		([1], [1]),
		([3, 1, 2], [1, 2, 3]),
		([2, 1, 2, 1], [1, 1, 2, 2]),
		([-3, 0, -1], [-3, -1, 0]),
	],
)
def test_bubble_sort(items, expected):
	assert bubble_sort(items) == expected


def test_bubble_sort_does_not_modify_input():
	items = [3, 1, 2]

	assert bubble_sort(items) == [1, 2, 3]
	assert items == [3, 1, 2]


def test_bubble_sort_accepts_iterables():
	assert bubble_sort(iter([4, 2, 3])) == [2, 3, 4]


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


def test_sum_of_squares_accepts_iterables():
	assert sum_of_squares(iter([2, 3])) == 13