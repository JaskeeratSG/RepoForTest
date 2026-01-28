"""
Test file for list operations
"""


def find_max(numbers):
    """Find the maximum value in a list"""
    if not numbers:
        return None
    return max(numbers)


def find_min(numbers):
    """Find the minimum value in a list"""
    if not numbers:
        return None
    return min(numbers)


def filter_even(numbers):
    """Filter even numbers from a list"""
    return [n for n in numbers if n % 2 == 0]


def sum_list(numbers):
    """Sum all numbers in a list"""
    return sum(numbers)


def test_find_max():
    """Test finding maximum value"""
    assert find_max([1, 5, 3, 9, 2]) == 9
    assert find_max([-1, -5, -3]) == -1
    assert find_max([42]) == 42
    assert find_max([]) is None


def test_find_min():
    """Test finding minimum value"""
    assert find_min([1, 5, 3, 9, 2]) == 1
    assert find_min([-1, -5, -3]) == -5
    assert find_min([42]) == 42
    assert find_min([]) is None


def test_filter_even():
    """Test filtering even numbers"""
    assert filter_even([1, 2, 3, 4, 5, 6]) == [2, 4, 6]
    assert filter_even([1, 3, 5]) == []
    assert filter_even([2, 4, 6]) == [2, 4, 6]
    assert filter_even([]) == []


def test_sum_list():
    """Test summing list elements"""
    assert sum_list([1, 2, 3, 4, 5]) == 15
    assert sum_list([-1, 1]) == 0
    assert sum_list([]) == 0
    assert sum_list([10]) == 10

