numbers = [10, 20, 30, 20, 10, 40]
seen = []
for n in numbers:
    if n in seen:
        print("First Repeating =", n)
        break
    seen.append(n)
