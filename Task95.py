products = ["Rice", "Oil", "Sugar"]
stock = [50, 30, 40]

while True:
    print("1. View Stock  2. Sale  3. Purchase  4. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        for i in range(len(products)):
            print(products[i], "-", stock[i])
    elif ch == 2:
        p = input("Enter product: ")
        if p in products:
            index = products.index(p)
            qty = int(input("Enter sale qty: "))
            if qty <= stock[index]:
                stock[index] = stock[index] - qty
                print("Updated Stock =", stock[index])
            else:
                print("Not enough stock")
        else:
            print("Product not found")
    elif ch == 3:
        p = input("Enter product: ")
        if p in products:
            index = products.index(p)
            qty = int(input("Enter purchase qty: "))
            stock[index] = stock[index] + qty
            print("Updated Stock =", stock[index])
        else:
            print("Product not found")
    elif ch == 4:
        break