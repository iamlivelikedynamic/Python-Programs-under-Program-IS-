def calculate_total_ticket_cost(no_of_adults, no_of_children):
    # Base ticket prices
    adult_rate = 37550.0
    child_rate = adult_rate / 3

    # Calculate base cost
    base_cost = (no_of_adults * adult_rate) + (no_of_children * child_rate)

    # Add 7% service tax
    tax = base_cost * 0.07
    cost_with_tax = base_cost + tax

    # Apply 10% discount
    discount = cost_with_tax * 0.10
    final_cost = cost_with_tax - discount

    # Round to 2 decimal places
    final_cost = round(final_cost, 2)

    return final_cost

# Test case 1
total_ticket_cost = calculate_total_ticket_cost(5, 2)
print("Total Ticket Cost:", total_ticket_cost)

# Test case 2
total_ticket_cost = calculate_total_ticket_cost(3, 1)
print("Total Ticket Cost:", total_ticket_cost)