numbers = [10, -5, 20, -3, 30, -1]
neg = []
pos = []
for n in numbers:
    if n < 0:
        neg.append(n)
    else:
        pos.append(n)
print(neg + pos)
# Output: [-5, -3, -1, 10, 20, 30]