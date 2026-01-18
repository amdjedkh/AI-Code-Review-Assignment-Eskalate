# Write your corrected implementation for Task 1 here.
# Do not modify `task1.py`.

def calculate_average_order_value(orders):
    total = 0.0
    valid = 0

    for order in orders:
        # FIX: check that 'status' key exists and exclude cancelled orders
        if "status" not in order or order["status"] == "cancelled":
            continue

        # FIX: check that 'amount' key exists and is a numeric value
        if "amount" not in order or not isinstance(order["amount"], (int, float)):
            continue

        # FIX: only valid orders are included in the sum and count
        total += order["amount"]
        valid += 1

    # FIX: avoid division by zero when there are no valid orders
    if valid == 0:
        return 0.0

    # FIX: divide by number of valid (non-cancelled) orders, not total orders
    return total / valid
