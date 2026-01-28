"""
Test file for edge cases and error handling
"""


def divide(a, b):
    """Divide two numbers with error handling"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def safe_get_item(items, index):
    """Safely get an item from a list"""
    if not items:
        return None
    if index < 0 or index >= len(items):
        return None
    return items[index]


def validate_email(email):
    """Basic email validation"""
    if not email or not isinstance(email, str):
        return False
    if "@" not in email:
        return False
    if "." not in email.split("@")[1]:
        return False
    return True


def test_divide():
    """Test division with edge cases"""
    assert divide(10, 2) == 5.0
    assert divide(9, 3) == 3.0
    assert divide(1, 2) == 0.5
    
    # Test division by zero
    try:
        divide(10, 0)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert str(e) == "Cannot divide by zero"


def test_safe_get_item():
    """Test safe item retrieval"""
    items = [1, 2, 3, 4, 5]
    
    assert safe_get_item(items, 0) == 1
    assert safe_get_item(items, 2) == 3
    assert safe_get_item(items, 4) == 5
    
    # Test edge cases
    assert safe_get_item(items, -1) is None
    assert safe_get_item(items, 10) is None
    assert safe_get_item([], 0) is None


def test_validate_email():
    """Test email validation"""
    assert validate_email("test@example.com") == True
    assert validate_email("user.name@domain.co.uk") == True
    
    # Test invalid emails
    assert validate_email("notanemail") == False
    assert validate_email("missing@domain") == False
    assert validate_email("@domain.com") == False
    assert validate_email("") == False
    assert validate_email(None) == False

