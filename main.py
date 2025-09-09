"""
Speed Coding Challenge - Main Runner
====================================
Run this file to test all your solutions!

This minigame contains 3 coding problems:
1. Reverse a String (reverse_string.py)
2. FizzBuzz (fizzbuzz.py)  
3. Make a Pyramid (pyramid.py)

Complete the functions in each file, then run this script to see your results!
"""

import sys
import os

# Add current directory to path so we can import the modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def run_all_tests():
    """Run all test cases and display results"""
    print("=" * 60)
    print("🚀 SPEED CODING CHALLENGE - TEST RESULTS")
    print("=" * 60)
    
    total_passed = 0
    total_tests = 0
    
    # Import and run tests for each problem
    try:
        from reverse_string import test_reverse_string
        print("\n" + "=" * 40)
        print("PROBLEM 1: REVERSE STRING")
        print("=" * 40)
        if test_reverse_string():
            total_passed += 1
        total_tests += 1
    except ImportError as e:
        print(f"❌ Could not import reverse_string: {e}")
    except Exception as e:
        print(f"❌ Error running reverse_string tests: {e}")
    
    try:
        from fizzbuzz import test_fizzbuzz
        print("\n" + "=" * 40)
        print("PROBLEM 2: FIZZBUZZ")
        print("=" * 40)
        if test_fizzbuzz():
            total_passed += 1
        total_tests += 1
    except ImportError as e:
        print(f"❌ Could not import fizzbuzz: {e}")
    except Exception as e:
        print(f"❌ Error running fizzbuzz tests: {e}")
    
    try:
        from pyramid import test_make_pyramid
        print("\n" + "=" * 40)
        print("PROBLEM 3: PYRAMID")
        print("=" * 40)
        if test_make_pyramid():
            total_passed += 1
        total_tests += 1
    except ImportError as e:
        print(f"❌ Could not import pyramid: {e}")
    except Exception as e:
        print(f"❌ Error running pyramid tests: {e}")
    
    # Display final results
    print("\n" + "=" * 60)
    print("🏆 FINAL RESULTS")
    print("=" * 60)
    print(f"Problems completed: {total_passed}/{total_tests}")
    
    if total_passed == total_tests:
        print("🎉 CONGRATULATIONS! You solved all problems!")
        print("You're ready for the next level of coding challenges!")
    elif total_passed > 0:
        print(f"👍 Great progress! You solved {total_passed} out of {total_tests} problems.")
        print("Keep working on the remaining problems!")
    else:
        print("💪 Don't give up! Read the problem descriptions carefully and try again.")
        print("Remember: every expert was once a beginner!")
    
    print("=" * 60)


def show_instructions():
    """Display instructions for the challenge"""
    print("=" * 60)
    print("🎯 SPEED CODING CHALLENGE - INSTRUCTIONS")
    print("=" * 60)
    print()
    print("Welcome to the Speed Coding Challenge!")
    print("Your mission: Complete 3 Python coding problems as fast as you can!")
    print()
    print("📁 PROBLEMS TO SOLVE:")
    print("1. reverse_string.py  - Reverse a string")
    print("2. fizzbuzz.py       - Classic FizzBuzz problem") 
    print("3. pyramid.py         - Create a pyramid with asterisks")
    print()
    print("🔧 HOW TO PLAY:")
    print("1. Open each Python file")
    print("2. Find the function with 'TODO: Implement this function'")
    print("3. Complete the function according to the instructions")
    print("4. Run this file (main.py) to test your solutions")
    print("5. Fix any failing tests and try again!")
    print()
    print("💡 TIPS:")
    print("- Read the docstrings and examples carefully")
    print("- Test your code frequently")
    print("- Don't modify the test cases!")
    print("- Ask for help if you get stuck")
    print()
    print("Ready to start? Run this file again to test your solutions!")
    print("=" * 60)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        show_instructions()
    else:
        run_all_tests()
