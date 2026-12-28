names = []
phones = []

while True:
    print("1. Add  2. Search  3. Update  4. Delete  5. View All  6. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        names.append(input("Enter name: "))
        phones.append(input("Enter phone: "))
        print("Contact Added")
    elif ch == 2:
        name = input("Enter name to search: ")
        if name in names:
            i = names.index(name)
            print(name, "-", phones[i])
        else:
            print("Not Found")
    elif ch == 3:
        name = input("Enter name to update: ")
        if name in names:
            i = names.index(name)
            phones[i] = input("Enter new phone: ")
            print("Updated")
        else:
            print("Not Found")
    elif ch == 4:
        name = input("Enter name to delete: ")
        if name in names:
            i = names.index(name)
            names.pop(i)
            phones.pop(i)
            print("Deleted")
        else:
            print("Not Found")
    elif ch == 5:
        for i in range(len(names)):
            print(names[i], "-", phones[i])
    elif ch == 6:
        break