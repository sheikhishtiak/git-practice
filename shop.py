ORDERS = [
    {"item": "coffee", "price": 3, "quantity": 2},
    {"item": "tea", "price": 2, "quantity": 1},
    {"item": "cake", "price": 4, "quantity": 3},
]


def total(orders):
    amount = 0
    for order in orders:
        amount = amount + order["price"] * order["quantity"]
    return amount


if __name__ == "__main__":
    print("Total:", total(ORDERS), "dollars")
