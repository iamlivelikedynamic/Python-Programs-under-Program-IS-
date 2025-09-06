"""Write a python program that displays a message as follows for a given number:

If it is a multiple of three, display "Zip"
If it is a multiple of five, display "Zap".
If it is a multiple of both three and five, display "Zoom".
If it does not satisfy any of the above given conditions, display "Invalid"."""

# Program to display message based on divisibility

# Input from the user
number = int(input("Enter a number: "))

# Logic to check the conditions
if number % 3 == 0 and number % 5 == 0:
    print("Zoom")  # Multiple of both 3 and 5
elif number % 3 == 0:
    print("Zip")   # Multiple of 3 only
elif number % 5 == 0:
    print("Zap")   # Multiple of 5 only
else:
    print("Invalid")  # Not a multiple of 3 or 5
