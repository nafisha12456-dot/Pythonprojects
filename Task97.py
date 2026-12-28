names = []
totals = []
averages = []

n = int(input("How many students: "))
for i in range(n):
    name = input("Enter name: ")
    m1 = int(input("Enter mark 1: "))
    m2 = int(input("Enter mark 2: "))
    m3 = int(input("Enter mark 3: "))
    total = m1 + m2 + m3
    avg = total / 3
    names.append(name)
    totals.append(total)
    averages.append(avg)

# Rank - sort by total descending
for i in range(n):
    for j in range(n-1):
        if totals[j] < totals[j+1]:
            totals[j], totals[j+1] = totals[j+1], totals[j]
            names[j], names[j+1] = names[j+1], names[j]
            averages[j], averages[j+1] = averages[j+1], averages[j]

print("Rank | Name | Total | Average | Grade")
for i in range(n):
    if averages[i] >= 90:
        grade = "A"
    elif averages[i] >= 75:
        grade = "B"
    elif averages[i] >= 60:
        grade = "C"
    elif averages[i] >= 35:
        grade = "D"
    else:
        grade = "F"
    print(i+1, names[i], totals[i], averages[i], grade)