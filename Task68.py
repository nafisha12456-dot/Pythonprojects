numbers = [1, 2, 3, 4, 3, 5]
for n in numbers:
    if numbers.count(n) > 1:
        print("Duplicate =", n)
        break
