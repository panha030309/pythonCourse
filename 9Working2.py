shop_name = input("Enter the shop name: ")

TAX_RATE = 1.1
DISCOUNT_RATE = 10.0 #DISCOUNT 10%

item_price = float(input("Enter the item price: "))
item_quantity = int(input("Enter the item quantity: "))
is_member = input("Are you a member?") == "yes"
total = item_price * TAX_RATE * item_quantity

#is_member.lower() == "yes"
#is_member.uper== "YES"


if is_member.strip().lower() == "yes":
    total = total - (total * DISCOUNT_RATE / 100 )

else:
    total = total

print(shop_name)
print(total)