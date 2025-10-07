def solution2(X):
    ones = []
    twos = []
    threes = []
    for element in X:
        if element == 1:
            ones.append(element)
        elif element == 2:
            twos.append(element)
        else:
            threes.append(element)
    return ones + twos + threes