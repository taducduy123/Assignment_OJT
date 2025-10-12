from math import inf

# The idea comes from  https://www.geeksforgeeks.org/dsa/maximum-subarray-sum-using-divide-and-conquer-algorithm/
def max_subarray_sum(arr):
    if len(arr) > 0:
        return max_subarray_sum_helper(arr, 0, len(arr) - 1)
    return None


def max_subarray_sum_helper(arr, left, right):
    #Divide & conquer recursion over [left, right]
    if left == right:
        return arr[left]
    mid = (left + right) // 2
    left_best  = max_subarray_sum_helper(arr, left, mid)
    right_best = max_subarray_sum_helper(arr, mid + 1, right)
    cross_best = max_crossing_sum(arr, left, mid, right)
    return max(left_best, right_best, cross_best)


def max_crossing_sum(a, left, mid, right):
    #Best subarray sum that crosses mid (includes a[mid] and a[mid+1])
    s = 0
    best_left = -inf
    for i in range(mid, left - 1, -1):
        s += a[i]
        if s > best_left:
            best_left = s

    s = 0
    best_right = -inf
    for j in range(mid + 1, right + 1):
        s += a[j]
        if s > best_right:
            best_right = s

    return best_left + best_right

#Usage
arr = [-2, -5, 6, -2, -3, 1, 5, -6]
print(max_subarray_sum(arr))