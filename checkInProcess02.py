luggage_weight=32
weight_limit=30  #Weight limit for the airline
extra_luggage_charge=0
if(luggage_weight>0 and luggage_weight<=weight_limit):
    print("Check-in cleared")
if(luggage_weight<=(weight_limit+10)):
    extra_luggage_charge=300*(luggage_weight-weight_limit)
if(luggage_weight >= (weight_limit+10)):
    extra_luggage_charge=500*(luggage_weight-weight_limit)
if(extra_luggage_charge>0):
    print("Please make the payment to clear check-in")
    print("Extra luggage charge is Rs.", extra_luggage_charge)
print(12*500)
print(12*300)
print(2*300)
