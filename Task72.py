list1 = [10, 20, 30]
list2 = [30, 40, 50]
union = []
for n in list1 + list2:
    if n not in union:
        union.append(n)
print(union)