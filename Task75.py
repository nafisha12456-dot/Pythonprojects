numbers = [10, 20, 30, 5, 6, 7, 8, 2]
longest = [numbers[0]]
current = [numbers[0]]
for i in range(1, len(numbers)):
    if numbers[i] > numbers[i-1]:
        current.append(numbers[i])
    else:
        if len(current) > len(longest):
            longest = current
        current = [numbers[i]]

if len(current) > len(longest):
    longest = current
print("Longest Run =", longest)
