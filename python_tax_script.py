# Bike cost calculator with tax

# Ask user for input
bike_price = float(input("Enter the bike price: $"))
tax_rate = float(input("Enter the tax rate (%): "))

# Formula: Total = Price + (Price × Tax%)
total_cost = bike_price + (bike_price * (tax_rate / 100))

# Output
print("\n--- Calculation Result ---")
print(f"Bike Price: ${bike_price:,.2f}")
print(f"Tax ({tax_rate}%): ${bike_price * (tax_rate / 100):,.2f}")
print(f"Total Cost: ${total_cost:,.2f}")




(example)

# Bike price
bike_price = 20000  

# Tax (75% of bike price)
tax = bike_price * 0.75  

# Total cost
total_cost = bike_price + tax  

# Output
print("Bike price: $", bike_price)
print("Tax (75%): $", tax)
print("Total cost: $", total_cost)

