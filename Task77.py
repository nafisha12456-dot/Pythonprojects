numbers = [10, 20, 30, 40]
target = int(input("Enter target: "))
for i in range(len(numbers)):
    total = 0
    for j in range(i, len(numbers)):
        total = total + numbers[j]
        if total == target:
            print(numbers[i:j+1])