def solution2(X):
    zeros = []
    non_zeros = []
    for element in X:
        if element == 0:
            zeros.append(element)
        else:
            non_zeros.append(element)
    return non_zeros + zeros


