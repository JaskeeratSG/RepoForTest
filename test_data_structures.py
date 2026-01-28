"""
Test file for data structure operations
"""


class Stack:
    """Simple stack implementation"""
    
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """Add an item to the stack"""
        self.items.append(item)
    
    def pop(self):
        """Remove and return the top item"""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()
    
    def peek(self):
        """Return the top item without removing it"""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]
    
    def is_empty(self):
        """Check if the stack is empty"""
        return len(self.items) == 0
    
    def size(self):
        """Return the size of the stack"""
        return len(self.items)


def test_stack_operations():
    """Test stack basic operations"""
    stack = Stack()
    
    # Test empty stack
    assert stack.is_empty() == True
    assert stack.size() == 0
    
    # Test push
    stack.push(1)
    stack.push(2)
    stack.push(3)
    
    assert stack.size() == 3
    assert stack.is_empty() == False
    
    # Test peek
    assert stack.peek() == 3
    
    # Test pop
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.pop() == 1
    
    assert stack.is_empty() == True


def test_stack_empty_operations():
    """Test stack error handling"""
    stack = Stack()
    
    try:
        stack.pop()
        assert False, "Should have raised IndexError"
    except IndexError:
        pass
    
    try:
        stack.peek()
        assert False, "Should have raised IndexError"
    except IndexError:
        pass

