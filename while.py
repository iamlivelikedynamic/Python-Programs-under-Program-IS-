# Modify the below code to pick exactly 10 baggage per iteration instead of accepting the input, execute and observe the result. 
# Note: 
#Execute the code only after making the necessary modifications.

baggage_count=100
no_of_baggage_picked=0
while(baggage_count>0):
    no_of_baggage_picked = 10
    # no_of_baggage_picked = (int)(input ("Number of baggage:"))
    # Taking input from the user..
    baggage_count = baggage_count - no_of_baggage_picked
    print("No. of baggage remaining:",baggage_count)