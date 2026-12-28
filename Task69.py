numbers = [10, 20, 10, 30, 20, 40]
for n in numbers:
    if numbers.count(n) == 1:
        print("First Non-Repeating =", n)
        break
