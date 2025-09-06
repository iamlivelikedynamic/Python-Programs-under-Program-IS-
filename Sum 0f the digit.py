# Program to find the sum of digits of a given number

# Initialize the number
number = 14587   # You can change this value to test other numbers
original_number = number  # Save original number for display

# Initialize sum variable
sum_of_digits = 0

# Extract each digit and add to the sum
while number > 0:
    digit = number % 10        # Get the last digit
    sum_of_digits += digit     # Add digit to sum
    number = number // 10      # Remove last digit

# Print the result
print(f"Sum of digits of {original_number} is {sum_of_digits}")
