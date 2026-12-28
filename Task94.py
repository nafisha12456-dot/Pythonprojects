names = []
salaries = []

n = int(input("How many employees: "))
for i in range(n):
    name = input("Enter name: ")
    sal = float(input("Enter salary: "))
    names.append(name)
    salaries.append(sal)

total = sum(salaries)
avg = total / len(salaries)
print("Total =", total)
print("Average =", avg)
print("Highest =", max(salaries))
print("Lowest =", min(salaries))
print("Employees Above Average:")
for i in range(len(names)):
    if salaries[i] > avg:
        print(names[i], "-", salaries[i])