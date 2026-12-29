def process_order(stock, order):
    for item in order:
        if order[item] > stock[item]:
            return "Order rejected: not enough " + item

    for item in order:
        stock[item] = stock[item] - order[item]

    return "Order accepted"


stock = {"boxes": 50, "tape": 20, "labels": 12}

print(process_order(stock, {"boxes": 10, "tape": 5}))
print(process_order(stock, {"labels": 30}))
print(stock)
