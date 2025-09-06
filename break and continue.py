# Go through the below code and guess the output. Assume A – Adult passenger, C- Child, FC – Flight Captain, FA – Flight Attendant, SP – Suspicious passenger. 

for passenger in "A","A", "FC", "C", "FA", "SP" , "A", "A" :
    if(passenger=="FC" or passenger=="FA"):
        print("No check required")
        continue
    if(passenger=="SP"):
        print("Declare emergency in the airport")
        break
    if(passenger=="A" or passenger=="C"):
        print("Proceed with normal security check")
        print("Check the person")
        print("Check for cabin baggage")

# When we want to stop a loop or break away from it we can use "break" statement.

# When we want to skip the remaining portion of loop statements and continue with the next iteration, we can use "continue" statement.

