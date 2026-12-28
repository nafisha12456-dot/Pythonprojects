numbers = [10, 15, 20, 25, 30]
even = []
odd = []
for n in numbers:
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)
print("Even list:", even)
print("Odd list:", odd)