numbers = [10, 20, 30, 40]
sorted_flag = True
for i in range(len(numbers)-1):
    if numbers[i] > numbers[i+1]:
        sorted_flag = False
        break

if sorted_flag:
    print("Sorted")
else:
    print("Not Sorted")
    