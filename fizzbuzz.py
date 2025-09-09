"""
Problem 2: FizzBuzz
==================
Complete the fizzbuzz function to return the classic FizzBuzz output.

Rules:
- For multiples of 3, return "Fizz"
- For multiples of 5, return "Buzz"  
- For multiples of both 3 and 5, return "FizzBuzz"
- For all other numbers, return the number as a string

Example:
    fizzbuzz(3) -> "Fizz"
    fizzbuzz(5) -> "Buzz"
    fizzbuzz(15) -> "FizzBuzz"
    fizzbuzz(7) -> "7"
"""

def fizzbuzz(n):
    """
    Return FizzBuzz output for the given number.
    
    Args:
        n (int): The number to process
        
    Returns:
        str: Fizz, Buzz, FizzBuzz, or the number as string
    """
    # TODO: Implement this function
    # Hint: Use modulo operator (%) to check divisibility
    pass


# Test cases - DO NOT MODIFY
def test_fizzbuzz():
    """Test the fizzbuzz function"""
    test_cases = [
        (1, "1"),
        (3, "Fizz"),
        (5, "Buzz"),
        (6, "Fizz"),
        (10, "Buzz"),
        (15, "FizzBuzz"),
        (30, "FizzBuzz"),
        (7, "7"),
        (9, "Fizz"),
        (20, "Buzz"),
        (45, "FizzBuzz"),
        (0, "FizzBuzz"),  # 0 is divisible by both 3 and 5
    ]
    
    print("Testing fizzbuzz function...")
    passed = 0
    total = len(test_cases)
    
    for i, (input_num, expected) in enumerate(test_cases, 1):
        try:
            result = fizzbuzz(input_num)
            if result == expected:
                print(f"✓ Test {i}: PASSED - {input_num} -> '{result}'")
                passed += 1
            else:
                print(f"✗ Test {i}: FAILED - {input_num} -> '{result}' (expected '{expected}')")
        except Exception as e:
            print(f"✗ Test {i}: ERROR - {input_num} raised {type(e).__name__}: {e}")
    
    print(f"\nFizzBuzz Results: {passed}/{total} tests passed")
    return passed == total


if __name__ == "__main__":
    test_fizzbuzz()
