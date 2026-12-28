descriptions = []
amounts = []
categories = []

while True:
    print("1. Add Expense  2. Total & Category-wise  3. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        d = input("Enter description: ")
        c = input("Enter category (Food/Travel/Other): ")
        a = float(input("Enter amount: "))
        descriptions.append(d)
        categories.append(c)
        amounts.append(a)
    elif ch == 2:
        print("Total Spending =", sum(amounts))
        for cat in set(categories):
            total = 0
            for i in range(len(categories)):
                if categories[i] == cat:
                    total = total + amounts[i]
            print(cat, "=", total)
    elif ch == 3:
        break