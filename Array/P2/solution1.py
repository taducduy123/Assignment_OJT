def solution1(X):
    pivot_zeros = move_elements_k_to_begin(0, 0, len(X)-1, X)
    pivot_ones = move_elements_k_to_begin(1, pivot_zeros+1, len(X)-1, X)


def move_elements_k_to_begin(k, p, q, X):
    pivot = p - 1
    i = p
    while i <= q:
        if X[i] == k:
            pivot += 1
            swap(i, pivot, X)
        i += 1
    return pivot


def swap(i, j, X):
    temp = X[i]
    X[i] = X[j]
    X[j] = temp



