numbers = [10, 20, 30, 40, 50]
x = int(input("Enter number: "))
count = 0
for n in numbers:
    if n > x:
        count = count + 1
print("Count =", count)