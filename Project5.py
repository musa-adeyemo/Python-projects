#  Shopping Cart Total

item1 = input("First-Item: ")
item2 = input("Second-Item: ")
item3 = input("Third-Item: ")

item1_price = float(input("First-Item Price: "))
item2_price = float(input("Second-Item Price: "))
item3_price = float(input("Third-Item Price: "))

item1_quantity = int(input("First-Item Quantity: "))
item2_quantity = int(input("Second-Item Quantity: "))
item3_quantity = int(input("Third-Item Quantity: "))

print(f"{item1}: {item1_price * item1_quantity}$")
print(f"{item2}: {item2_price * item2_quantity}$")
print(f"{item3}: {item3_price * item3_quantity}$")

subtotal = (item1_price * item1_quantity) + (item2_price * item2_quantity) + (item3_price * item3_quantity)
print(f"Your Subtotal: {subtotal}$")

vat = (7.5/100) * subtotal
print(f"Your vat bill: {round(vat,2)}$")

total = vat + subtotal
print(f"Your Final bill: {round(total, 2)}$")