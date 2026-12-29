REORDER_LEVEL = 10


def process_order(stock, order):
    if not order:
        return "Order rejected: empty order"

    for item in order:
        if item not in stock:
            return "Order rejected: unknown item " + str(item)
        if type(order[item]) is not int or order[item] <= 0:
            return "Order rejected: invalid quantity for " + str(item)
        if order[item] > stock[item]:
            return "Order rejected: not enough " + str(item)

    for item in order:
        stock[item] = stock[item] - order[item]

    return "Order accepted"


def low_stock(stock):
    items = []
    for item in stock:
        if stock[item] < REORDER_LEVEL:
            items.append(item)
    return items


if __name__ == "__main__":
    stock = {"boxes": 50, "tape": 20, "labels": 12}

    print(process_order(stock, {"boxes": 10, "tape": 5}))
    print(process_order(stock, {"labels": 30}))
    print(process_order(stock, {"labels": 4}))
    print("Low stock:", low_stock(stock))
    print(process_order(stock, {"pallets": 1}))
    print(process_order(stock, {"tape": -5}))
    print(process_order(stock, {"tape": 2.5}))
    print(process_order(stock, {}))
