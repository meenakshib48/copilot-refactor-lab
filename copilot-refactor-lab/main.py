"""Sorting and numeric utility functions."""


def bubble_sort(items):
	"""Return a sorted copy of *items* using bubble sort.

	The input iterable is not modified. Equal items retain their original
	order.

	Args:
		items: An iterable whose elements can be compared with ``>``.

	Returns:
		A new list containing the items in ascending order.

	Raises:
		TypeError: If the items cannot be compared with one another.
	"""
	# Refactored bubble sort implementation.
	result = list(items)

	for end in range(len(result) - 1, 0, -1):
		swapped = False
		for index in range(end):
			if result[index] > result[index + 1]:
				result[index], result[index + 1] = result[index + 1], result[index]
				swapped = True
		if not swapped:
			break

	return result


def sum_of_squares(numbers):
	"""Return the sum of the squares of the values in *numbers*.

	Args:
		numbers: An iterable of values that support multiplication and addition.

	Returns:
		The sum of each value multiplied by itself. Returns ``0`` for an empty
		iterable.
	"""
	# Simplified implementation.
	return sum(n * n for n in numbers)

