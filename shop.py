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


def count_items(orders):
    count = 0
    for order in orders:
        count = count + order["quantity"]
    return count


if __name__ == "__main__":
    print("Items:", count_items(ORDERS))
    print("Total:", total(ORDERS), "dollars")

    print("Thank you for your visit. We open at 8. See you soon!")
