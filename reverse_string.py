"""
Problem 1: Reverse a String
==========================
Complete the reverse_string function to return the input string reversed.

Example:
    reverse_string("hello") -> "olleh"
    reverse_string("Python") -> "nohtyP"
    reverse_string("") -> ""
"""

def reverse_string(text):
    """
    Reverse the input string.
    
    Args:
        text (str): The string to reverse
        
    Returns:
        str: The reversed string
    """
    # TODO: Implement this function
    # Hint: You can use slicing or a loop
    return text[::-1]


# Test cases - DO NOT MODIFY
def test_reverse_string():
    """Test the reverse_string function"""
    test_cases = [
        ("hello", "olleh"),
        ("Python", "nohtyP"),
        ("", ""),
        ("a", "a"),
        ("12345", "54321"),
        ("Hello World!", "!dlroW olleH"),
        ("racecar", "racecar"),  # palindrome
    ]
    
    print("Testing reverse_string function...")
    passed = 0
    total = len(test_cases)
    
    for i, (input_str, expected) in enumerate(test_cases, 1):
        try:
            result = reverse_string(input_str)
            if result == expected:
                print(f"✓ Test {i}: PASSED - '{input_str}' -> '{result}'")
                passed += 1
            else:
                print(f"✗ Test {i}: FAILED - '{input_str}' -> '{result}' (expected '{expected}')")
        except Exception as e:
            print(f"✗ Test {i}: ERROR - '{input_str}' raised {type(e).__name__}: {e}")
    
    print(f"\nReverse String Results: {passed}/{total} tests passed")
    return passed == total


if __name__ == "__main__":
    test_reverse_string()
