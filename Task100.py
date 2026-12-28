titles = []
authors = []
available = []  # True = Available, False = Issued

while True:
    print("1. Add Book  2. Search  3. Issue  4. Return  5. View All  6. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        titles.append(input("Enter title: "))
        authors.append(input("Enter author: "))
        available.append(True)
        print("Book Added")
    elif ch == 2:
        t = input("Enter title to search: ")
        if t in titles:
            i = titles.index(t)
            print(t, "-", authors[i], "-", "Available" if available[i] else "Issued")
        else:
            print("Book Not Found")
    elif ch == 3:
        t = input("Enter title to issue: ")
        if t in titles:
            i = titles.index(t)
            if available[i]:
                available[i] = False
                print("Book Issued")
            else:
                print("Already Issued")
        else:
            print("Book Not Found")
    elif ch == 4:
        t = input("Enter title to return: ")
        if t in titles:
            i = titles.index(t)
            available[i] = True
            print("Book Returned")
        else:
            print("Book Not Found")
    elif ch == 5:
        for i in range(len(titles)):
            print(titles[i], "-", authors[i], "-", "Available" if available[i] else "Issued")
    elif ch == 6:
        break