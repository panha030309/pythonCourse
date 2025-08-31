# This code is a simple shopping bill calculator program
# It displays information about a motorcycle and checks for VIP membership discounts.
a = "BMW MOTORRAD"

# Bike price
bike_price = 30000  

# Tax (75% of bike price)
b1 = "100%"
b2 = "20%"
tax_rate = 0.75
tax = bike_price * 0.75  

# Total cost
total_cost = bike_price + tax  

#total discount
b1b = "0%"
b2b = "20%"

#Bike details
c = "1000cc Motorcycle"

# Price of the bike
d = "30,000$"

#Bike model and description
e = "S1000RR 2023"

# Description of the bike
f = "From factory to the road, the S1000RR is a masterpiece of engineering and performance. With its powerful 1000cc engine, advanced electronics, and aerodynamic design, it delivers an exhilarating riding experience that is second to none."

# Special offer for VIP members
g = "VIP MEMBER DISCOUNT 20%"
if g == "VIP MEMBER DISCOUNT 20%":
    print("Congratulations! You are eligible for a special offer.")
    vip_member = input("Are you a VIP member? (yes/no): ")
    if vip_member == "yes":
        while b2b == "20%":
            print("Congratulations! You are eligible for a special offer.")
            break
    if vip_member == "no":
        while b1b == "100%":
            print("Sorry, you are not eligible for a special offer.")
            print("You can still enjoy our regular offers.")
    while vip_member not in ("yes", "no"):
        print("Invalid input. Please enter 'yes' or 'no'.")
        vip_member = input("Are you a VIP member? (yes/no): ")

    if vip_member == "yes":
        discount = 0.5  # 20% discount
        total_cost = bike_price * discount
        print("Congratulations! You get a 20% discount!")
        print("Total cost after discount: $", total_cost)
    else:
        tax_rate = 1.25  # 100% tax
        tax = bike_price * tax_rate
        total_cost = bike_price + tax
        print("Sorry, you are not eligible for a special offer.")
        print("Total cost with regular tax (100%): $", total_cost)
        print("Invalid input. Please enter 'yes' or 'no'.")
        vip_member = input("Are you a VIP member? (yes/no): ")
    if vip_member == "yes":
        print("Congratulations! You are eligible for a special offer.")
    else:
        print("Sorry, you are not eligible for a special offer.")    

#Bike brand 
print("Welcome to the BMW MOTORRAD shopping bill calculator program!")
print("Brand:", a)
print("Tax:", b1, b2) 
print("Engine Capacity:", c)
print("Price:", d)


#bike cost details
print("Bike model:", e)
print("Bike price: $", bike_price)
if 'vip_member' in locals() and vip_member == "yes":
    print("Tax: 100%")
    print("Discount: 20%")
    print("Total cost after discount: $", total_cost)
else:
    print("Tax: 100%")
    print("Discount: 0%")
    print("Total cost: $", total_cost)
print("Total cost after discount: $", total_cost)
print("Total cost: $", total_cost)

# details
print("Description:", f)
print("Special Offer:", g)
print("Thank you for choosing BMW MOTORRAD!")
print("Enjoy your ride with the S1000RR 2023!")
