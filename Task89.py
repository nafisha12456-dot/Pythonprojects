matrix = [[1, 9, 3],
          [4, 5, 8],
          [7, 2, 6]]

for col in range(len(matrix[0])):
    largest = matrix[0][col]
    for row in matrix:
        if row[col] > largest:
            largest = row[col]
    print("Column", col+1, "Largest =", largest)