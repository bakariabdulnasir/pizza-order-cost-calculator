# pizza order cost calculator
# This program calculates the total cost of a pizza order
# based on pizza size, number of toppings, and delivery distance.


# Ask user for pizza size
pizza_size = input("Enter pizza size (small or large): ").lower()

# Ask user for number of toppings
num_toppings = int(input("Enter number of toppings: "))

# Ask user for delivery distance in miles
delivery_distance = float(input("Enter delivery distance in miles: "))


#  Base Cost Calculation 

# Determine base price using conditional statements
if pizza_size == "small":
    base_prize = 8
elif pizza_size == "large":
    base_prize = 12
else:
    print("Invalid pizza size selected.")
    base_prize = 0  # Default to 0 if invalid input


# Topping Cost Calculation 

# Each topping costs $1
topping_cost = num_toppings * 1


# Delivery Fee Calculation 

# If delivery distance is 0, assume pickup (no fee)
if delivery_distance == 0:
    delivery_fee = 0
elif delivery_distance <= 5:
    delivery_fee = 2
else:
    # $2 for first 5 miles + $1 for each additional mile
    delivery_fee = 2 + (delivery_distance - 5) * 1


# Total Cost Calculation

total_cost = base_prize + topping_cost + delivery_fee


#  print 

print(f"\nOrder Summary:")
print(f"Pizza Size: {pizza_size.capitalize()}")
print(f"Toppings: {num_toppings}")
print(f"Delivery Distance: {delivery_distance} miles")
print(f"Total Cost: ${total_cost:.2f}")