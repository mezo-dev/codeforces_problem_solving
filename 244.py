def beautiful_matrix(matrix) -> int:
    row = 0
    column = 0
    
    for i in range(5):

        for j in range(5):

            if matrix[i][j] == 1:

                row = i
                column = j

                return abs(row - 2) + abs(column - 2)


matrix = [list(map(int, input().split())) for _ in range(5)]
print(beautiful_matrix(matrix))