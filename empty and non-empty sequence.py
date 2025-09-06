# In case of for loops in Python, as initialization and change of value are automatically taken care, while testing we just need to test it with

# an empty sequence

# a non-empty sequence

num_list = [1,2]
for num in num_list:
    print(num, end = " ")
    
    

# Description                 num_list          Expected Output

# Empty Sequence                 []                 No output

# Non-empty seqeunce         [1,2,3,4,5]            1 2 3 4 5

# If there is any logic inside the for loop, additionally test it using the technique applicable for it.

 