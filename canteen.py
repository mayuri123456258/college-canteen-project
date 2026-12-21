 College Canteen Order Queue
# Using Queue (FIFO)

orders = []

print("================================")
print("   COLLEGE CANTEEN ORDER SYSTEM")
print("================================")

n = int(input("Enter number of orders: "))

# Accept food orders
for i in range(n):
    food = input(f"Enter order {i+1}: ")
    orders.append(food)

print("\nAll Orders:", orders)

# Complete first order
if len(orders) > 0:
    completed = orders.pop(0)
    print("\nCompleted Order:", completed)
else:
    print("\nNo orders available!")

# Display remaining orders
print("\nRemaining Orders:")

if len(orders) > 0:
    for order in orders:
        print("-", order)
else:
    print("No pending orders.")

print("\nThank You!")
