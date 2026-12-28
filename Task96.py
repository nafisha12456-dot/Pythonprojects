students = []
attendance = []  # list of lists

n = int(input("How many students: "))
days = int(input("How many days: "))

for i in range(n):
    name = input("Enter student name: ")
    students.append(name)
    print("Enter P for Present, A for Absent for", name)
    daily = []
    for d in range(days):
        s = input(f"Day {d+1}: ").upper()
        daily.append(s)
    attendance.append(daily)

for i in range(n):
    present = attendance[i].count("P")
    percentage = present / days * 100
    print(students[i], "- Present:", present, "/", days, "- Percentage:", percentage, "%")