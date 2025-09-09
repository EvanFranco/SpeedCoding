"""
Problem 3: Make a Pyramid with *'s
==================================
Complete the make_pyramid function to create a pyramid pattern using asterisks.

The pyramid should be centered and have the specified number of rows.
Each row should have an odd number of asterisks (1, 3, 5, 7, ...).

Example for height=3:
   *
  ***
 *****

Example for height=5:
    *
   ***
  *****
 *******
*********
"""

def make_pyramid(height):
    """
    Create a pyramid pattern using asterisks.
    
    Args:
        height (int): The number of rows in the pyramid
        
    Returns:
        str: The pyramid pattern as a multi-line string
    """
    # TODO: Implement this function
    # Hint: 
    # - Each row has 2*i + 1 asterisks (where i is the row index starting from 0)
    # - Each row needs proper spacing to center the asterisks
    # - Use newline characters to separate rows
    pass


# Test cases - DO NOT MODIFY
def test_make_pyramid():
    """Test the make_pyramid function"""
    test_cases = [
        (1, "*\n"),
        (2, " * \n***\n"),
        (3, "  *  \n *** \n*****\n"),
        (4, "   *   \n  ***  \n ***** \n*******\n"),
        (5, "    *    \n   ***   \n  *****  \n ******* \n*********\n"),
    ]
    
    print("Testing make_pyramid function...")
    passed = 0
    total = len(test_cases)
    
    for i, (input_height, expected) in enumerate(test_cases, 1):
        try:
            result = make_pyramid(input_height)
            if result == expected:
                print(f"✓ Test {i}: PASSED - Height {input_height}")
                passed += 1
            else:
                print(f"✗ Test {i}: FAILED - Height {input_height}")
                print(f"Expected:\n{repr(expected)}")
                print(f"Got:\n{repr(result)}")
        except Exception as e:
            print(f"✗ Test {i}: ERROR - Height {input_height} raised {type(e).__name__}: {e}")
    
    print(f"\nPyramid Results: {passed}/{total} tests passed")
    return passed == total


def display_pyramid_examples():
    """Display example pyramids for reference"""
    print("\nExample pyramids:")
    for height in [1, 3, 5]:
        print(f"\nHeight {height}:")
        print(make_pyramid(height))


if __name__ == "__main__":
    test_make_pyramid()
    display_pyramid_examples()
