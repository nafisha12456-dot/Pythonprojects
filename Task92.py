products = []
quantities = []
prices = []

while True:
    print("1. Add Product  2. Bill  3. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        p = input("Enter product: ")
        q = int(input("Enter quantity: "))
        pr = float(input("Enter price: "))
        products.append(p)
        quantities.append(q)
        prices.append(pr)
    elif ch == 2:
        subtotal = 0
        for i in range(len(products)):
            total = quantities[i] * prices[i]
            print(products[i], "-", quantities[i], "x", prices[i], "=", total)
            subtotal = subtotal + total
        if subtotal >= 1000:
            discount = subtotal * 10 / 100
        else:
            discount = 0
        print("Subtotal =", subtotal)
        print("Discount =", discount)
        print("Final Bill =", subtotal - discount)
    elif ch == 3:
        break