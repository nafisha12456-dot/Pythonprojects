tasks = []
status = []  # False = Pending, True = Done

while True:
    print("1. Add Task  2. View Tasks  3. Complete Task  4. Delete Task  5. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        task = input("Enter task: ")
        tasks.append(task)
        status.append(False)
    elif ch == 2:
        for i in range(len(tasks)):
            s = "Done" if status[i] else "Pending"
            print(i+1, ".", tasks[i], "-", s)
    elif ch == 3:
        n = int(input("Enter task number to complete: ")) - 1
        if 0 <= n < len(tasks):
            status[n] = True
            print("Task Completed")
        else:
            print("Invalid Number")
    elif ch == 4:
        n = int(input("Enter task number to delete: ")) - 1
        if 0 <= n < len(tasks):
            tasks.pop(n)
            status.pop(n)
            print("Task Deleted")
        else:
            print("Invalid Number")
    elif ch == 5:
        break