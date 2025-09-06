# Modify the program to accept the year of birth and current year and display <name> "is" <years> "old". 

# Note: Input provided by the user is always considered to be a string. You may have to convert it to the appropriate type.

# Hint: num=(int) (input(“Enter a number:”))

#PF-Tryout
name=input("Enter your name:")
year_of_birth = int(input("Enter your year of birth : "))
current_year = int(input("Enter the current year: "))
print(f"{name} is {current_year-year_of_birth} year old.")
