def solution1(X):
    i = 0
    pivot = len(X)-1
    while i < pivot:
        if X[i] == 0:
            insert_to_end(i, X)
            pivot -= 1
        else:
            i += 1

def insert_to_end(i, X):
    temp = X[i]
    for k in range(i, len(X)-1):
        X[k] = X[k+1]
    X[len(X)-1] = temp