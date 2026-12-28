mixed = ["apple", 10, 5.5, "banana", 20, True, 30]
numbers = [x for x in mixed if type(x) == int or type(x) == float]
print(numbers)