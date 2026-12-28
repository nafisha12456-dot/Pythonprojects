numbers = [10, 20, 30, 40, 50]
k = int(input("Enter K: "))
k = k % len(numbers)
result = numbers[-k:] + numbers[:-k]
print(result)
# If K=2 Output: [40, 50, 10, 20, 30]
