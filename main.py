def calculate_total(price, quantity):
    return price * quantity


def checkout(product, price, quantity):
    total = calculate_total(price, quantity)
    return {"product": product, "total": total}


print(checkout("Test product", 100, 2))
