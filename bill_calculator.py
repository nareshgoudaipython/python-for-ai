product = input("Enter product name: ")
unit_price = float(input("Enter product price: "))
quantity = int(input("Enter product quantity: "))   
discount = float(input("Enter discount percentage: "))
discount = discount / 100 * (unit_price * quantity)  # Calculate discount amount

total_cost = unit_price * quantity
payable_amount = total_cost - discount

print("Product Details:")
print("==============================")


print(f"Product name: {product}")
print(f"Unit price: {unit_price}")
print(f"Quantity: {quantity}")
print(f"Total cost: {total_cost}")
print(f"Discount: {discount}")
print(f"Payable amount: {payable_amount}")


print("==============================")


