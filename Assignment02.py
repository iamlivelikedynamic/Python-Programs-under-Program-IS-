# Problem Statement
# Write a python function to check whether three given numbers can form the sides of a triangle. 
# Hint: Three numbers can be the sides of a triangle if none of the numbers are greater than or equal to the sum of the other two numbers.

def is_triangle(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        return True
    else:
        return False


side1 = int(input("Enter the first side of a triangle   : "))
side2 = int(input("Enter the second side of a triangle  : "))
side3 = int(input("Enter the third side of a triangle   : "))

if is_triangle(side1, side2, side3):
    print("The given sides can form a triangle.")
else:
    print("The given sides cannot form a triangle.")
