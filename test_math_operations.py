"""
Test file for mathematical operations
"""

import math


def calculate_area(radius):
    """Calculate the area of a circle"""
    return math.pi * radius ** 2


def calculate_perimeter(length, width):
    """Calculate the perimeter of a rectangle"""
    return 2 * (length + width)


def is_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def test_calculate_area():
    """Test circle area calculation"""
    assert abs(calculate_area(1) - math.pi) < 0.0001
    assert abs(calculate_area(2) - 4 * math.pi) < 0.0001
    assert calculate_area(0) == 0


def test_calculate_perimeter():
    """Test rectangle perimeter calculation"""
    assert calculate_perimeter(5, 3) == 16
    assert calculate_perimeter(10, 10) == 40
    assert calculate_perimeter(1, 1) == 4


def test_is_prime():
    """Test prime number detection"""
    assert is_prime(2) == True
    assert is_prime(3) == True
    assert is_prime(4) == False
    assert is_prime(17) == True
    assert is_prime(1) == False
    assert is_prime(0) == False

