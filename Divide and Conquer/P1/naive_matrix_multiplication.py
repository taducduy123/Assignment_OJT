def naive_matrix_multiplication(A, B):
    num_rows_A, num_cols_A = len(A), len(A[0])
    num_rows_B, num_cols_B = len(B), len(B[0])
    if num_cols_A != num_rows_B:
        return None

    P = [[None] * num_cols_B] * num_rows_A
    for i in range(num_rows_A):
        for j in range(num_cols_B):
            P[i][j] = 0
            for k in range(num_cols_A):
                P[i][j] += A[i][k] * B[k][j]
    return P


#Usage
A = [[1, 1, 1, 1],
     [1, 1, 1, 1],
     [1, 1, 1, 1]]

B = [[2, 2, 2],
     [2, 2, 2],
     [2, 2, 2],
     [2, 2, 2]]

print(naive_matrix_multiplication(A, B))
