def solution(X, goalSum):
    hash_map = {}
    for (i, element) in enumerate(X):
        if goalSum - element not in hash_map:
            hash_map[element] = i
        else:
            return True
    return False


X = [10, 10, 10, 10, 10, 20, 30]
goalSum = 20
print(solution(X, goalSum))