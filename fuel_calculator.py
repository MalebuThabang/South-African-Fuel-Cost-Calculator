# South African Fuel Cost Calculator

# Step 1: Ask user for kilometers
kilometers = float(input("How many kilometers do you want to drive? "))

# Step 2: Ask for current petrol price per liter
petrol_price = float(input("What is the current petrol price per liter (e.g., 22.45): R"))

# Step 3: Calculate liters needed (1 liter per 10 km)
liters_needed = kilometers / 10

# Step 4: Calculate total cost
total_cost = liters_needed * petrol_price

# Step 5: Round to 2 decimal places
total_cost_rounded = round(total_cost, 2)

# Display results
print("\n" + "="*40)
print("FUEL COST CALCULATION")
print("="*40)
print(f"Distance: {kilometers} km")
print(f"Petrol price: R{petrol_price:.2f} per liter")
print(f"Fuel needed: {liters_needed:.2f} liters")
print(f"Total cost: R{total_cost_rounded}")
print("="*40)