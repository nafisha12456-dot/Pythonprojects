list1 = [10, 30, 50]
list2 = [20, 40, 60]
merged = []
i = 0
j = 0
while i < len(list1) and j < len(list2):
    if list1[i] < list2[j]:
        merged.append(list1[i])
        i = i + 1
    else:
        merged.append(list2[j])
        j = j + 1

merged.extend(list1[i:])
merged.extend(list2[j:])
print(merged)