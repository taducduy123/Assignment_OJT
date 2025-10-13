MOD = 998244353

def count_reachable(arr, l, r):
    # base case
    if l >= r:
        return 1

    # find index of minimum element
    min_index = l
    for i in range(l, r + 1):
        if arr[i] < arr[min_index]:
            min_index = i

    # divide: two independent parts
    left = count_reachable(arr, l, min_index - 1)
    right = count_reachable(arr, min_index + 1, r)

    # combine: multiply ways of left and right parts
    # multiply by 2 to represent two possible processing orders
    total = (left * right * 2) % MOD
    return total


# ---- main ----
t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    print(count_reachable(arr, 0, n - 1) % MOD)


# # Usage
# p1 = [2, 1]
# p2 = [2, 4, 1, 3]
# p3 = [10, 2, 6, 3, 4]
# print(f"The number of reachable array (modulo {MOD}) of {p1} is: {count_reachable(p1, 0, len(p1) - 1)}")
# print(f"The number of reachable array (modulo {MOD}) of {p2} is: {count_reachable(p2, 0, len(p2) - 1)}")
# print(f"The number of reachable array (modulo {MOD}) of {p3} is: {count_reachable(p3, 0, len(p3) - 1)}")