list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
result = []
for n in list1:
    if n not in list2:
        result.append(n)
print(result)