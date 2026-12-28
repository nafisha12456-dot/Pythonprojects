list1 = [10, 20, 20, 30, 40]
list2 = [20, 20, 30, 50]
result = []
temp = list2.copy()
for n in list1:
    if n in temp:
        result.append(n)
        temp.remove(n)
print(result)
