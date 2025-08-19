def transpose(matrix):

    rows = len(matrix)
    columns = len(matrix[0])

    transpose_mat = [[matrix[j][i] for j in range(rows)] for i in range(columns)]
    return transpose_mat

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(transpose(matrix))