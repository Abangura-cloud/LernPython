total_orders = 0  # Global variable


def calculate_order(
    price: float, quantity: int = 1, discount: float = 0.0
) -> float:
    global total_orders  # Needed in Python to modify the global variable!
    total_orders += 1
    final_price = (price * quantity) - discount  # Local variable
    return final_price


order1 = calculate_order(price=20.0)
order2 = calculate_order(price=20.0, quantity=2, discount=10.0)

print(f'Order 1: {order1:.2f}€')
print(f'Order 2: {order2:.2f}€')
print(f'Total Orders Processed: {total_orders}')  # Prints 2!
