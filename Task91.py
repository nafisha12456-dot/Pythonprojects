names = []
marks = []

while True:
    print("1. Add Student  2. Display  3. Class Average  4. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        name = input("Enter name: ")
        mark = int(input("Enter marks: "))
        names.append(name)
        marks.append(mark)
    elif ch == 2:
        for i in range(len(names)):
            print(names[i], "-", marks[i])
    elif ch == 3:
        if len(marks) > 0:
            print("Class Average =", sum(marks) / len(marks))
        else:
            print("No students")
    elif ch == 4:
        break
    else:
        print("Invalid Choice")