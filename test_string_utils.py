"""
Test file for string utility functions
"""


def reverse_string(s):
    """Reverse a string"""
    return s[::-1]


def count_words(text):
    """Count the number of words in a text"""
    return len(text.split())


def is_palindrome(s):
    """Check if a string is a palindrome"""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def capitalize_words(text):
    """Capitalize the first letter of each word"""
    return " ".join(word.capitalize() for word in text.split())


def test_reverse_string():
    """Test string reversal"""
    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    assert reverse_string("Python") == "nohtyP"


def test_count_words():
    """Test word counting"""
    assert count_words("hello world") == 2
    assert count_words("one") == 1
    assert count_words("") == 0
    assert count_words("  multiple   spaces   ") == 2


def test_is_palindrome():
    """Test palindrome detection"""
    assert is_palindrome("racecar") == True
    assert is_palindrome("hello") == False
    assert is_palindrome("A man a plan a canal Panama") == True
    assert is_palindrome("") == True


def test_capitalize_words():
    """Test word capitalization"""
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("python programming") == "Python Programming"
    assert capitalize_words("") == ""

