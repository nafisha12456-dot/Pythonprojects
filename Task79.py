numbers = [10, 20, 30, 40, 50, 60, 70]
size = int(input("Enter chunk size: "))
for i in range(0, len(numbers), size):
    print(numbers[i:i+size])