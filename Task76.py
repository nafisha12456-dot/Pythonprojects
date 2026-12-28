numbers = [-2, 10, -3, 20, -5, 30]
max_sum = numbers[0]
current = numbers[0]
for n in numbers[1:]:
    if current + n > n:
        current = current + n
    else:
        current = n
    if current > max_sum:
        max_sum = current
print("Max Sum =", max_sum)