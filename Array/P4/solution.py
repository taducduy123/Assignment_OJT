def solution(arr):
    if len(arr) >= 2:
        arr.sort()
        return max(arr[0] * arr[1], arr[-1] * arr[-2])
    return None
