"""
Example test file using pytest
"""

def add_numbers(a, b):
    """Simple function to add two numbers"""
    return a + b


def multiply_numbers(a, b):
    """Simple function to multiply two numbers"""
    return a * b


def test_add_numbers():
    """Test the add_numbers function"""
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0


def test_multiply_numbers():
    """Test the multiply_numbers function"""
    assert multiply_numbers(2, 3) == 6
    assert multiply_numbers(-1, 5) == -5
    assert multiply_numbers(0, 100) == 0


def test_add_and_multiply():
    """Test combining operations"""
    result = add_numbers(2, 3)
    assert multiply_numbers(result, 2) == 10

