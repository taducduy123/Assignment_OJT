import numpy as np

def strassen(A, B):        # Assume that size of A and B are power of 2
    if len(A) <= 2:
        return np.array(naive_matrix_multiplication(A, B))
    a, b, c, d = split(A)
    e, f, g, h = split(B)
    p1 = strassen(a+d, e+h)
    p2 = strassen(d, g-e)
    p3 = strassen(a+b, h)
    p4 = strassen(b-d, g+h)
    p5 = strassen(a, f-h)
    p6 = strassen(c+d, e)
    p7 = strassen(a-c, e+f)
    C11 = p1 + p2 - p3 + p4
    C12 = p5 + p3
    C21 = p6 + p2
    C22 = p5 + p1 - p6 - p7
    C = np.vstack((np.hstack((C11, C12)), np.hstack((C21, C22))))
    return C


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


def split(matrix):
    n = len(matrix)
    return matrix[:n//2, :n//2], matrix[:n//2, n//2:], matrix[n//2:, :n//2], matrix[n//2:, n//2:]



# Usage
A = np.array([[1, 1, 1, 1],
              [1, 1, 1, 1],
              [1, 1, 1, 1],
              [1, 1, 1, 1]])

B = np.array([[2, 2, 2, 2],
              [2, 2, 2, 2],
              [2, 2, 2, 2],
              [2, 2, 2, 2]])

print(strassen(A, B))


