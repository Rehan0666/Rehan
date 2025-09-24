"""
Program to analyze a number:
- Check if it is even or odd
- Check if it is positive, negative, or zero
- Find its square
- Find its cube
"""

def check_even_odd(num):
    """Return whether the number is Even or Odd."""
    # Even if divisible by 2, otherwise Odd
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

def check_sign(num):
    """Return whether the number is Positive, Negative, or Zero."""
    # Compare number to zero
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

def find_square(num):
    """Return the square of the number."""
    # Square = number ^ 2
    return num ** 2

def find_cube(num):
    """Return the cube of the number."""
    # Cube = number ^ 3
    return num ** 3

def main():
    """Main function to run the program."""
    # Read input from user
    number = int(input("Enter a number: "))

    # Processing
    square = find_square(number)
    cube = find_cube(number)
    sign = check_sign(number)
    parity = check_even_odd(number)

    # Output results
    print("Number:", number)
    print("Even/Odd:", parity)
    print("Sign:", sign)
    print("Square:", square)
    print("Cube:", cube)

if __name__ == "__main__":
    main()
