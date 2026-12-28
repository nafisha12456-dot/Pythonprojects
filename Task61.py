numbers = [0, 10, 0, 20, 30, 0, 40]
result = []
zeros = 0
for n in numbers:
    if n == 0:
        zeros = zeros + 1
    else:
        result.append(n)

for i in range(zeros):
    result.append(0)
print(result)
# Output: [10, 20, 30, 40, 0, 0, 0]