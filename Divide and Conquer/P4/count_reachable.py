MOD = 998244353

def count_reachable(p):
    memo = {}
    return F(p, 0, len(p) - 1, memo) % MOD


def F(p, l, r, memo):
    if l > r:
        return 1
    if l == r:
        return 1
    key = (l, r)
    if key in memo:
        return memo[key]

    # tìm vị trí m của phần tử nhỏ nhất trên p[l..r]
    m = l
    for i in range(l + 1, r + 1):
        if p[i] < p[m]:
            m = i

    # sum_{x=l..m} F(l, x-1)
    left_sum = 0
    for x in range(l, m + 1):
        left_sum = (left_sum + F(p, l, x - 1, memo)) % MOD

    # sum_{y=m..r} F(y+1, r)
    right_sum = 0
    for y in range(m, r + 1):
        right_sum = (right_sum + F(p, y + 1, r, memo)) % MOD

    memo[key] = (left_sum * right_sum) % MOD
    return memo[key]


# Usage
p1 = [2, 1]
p2 = [2, 4, 1, 3]
p3 = [10, 2, 6, 3, 4]
print(f"The number of reachable array (modulo {MOD}) of {p1} is: {count_reachable(p1)}")
print(f"The number of reachable array (modulo {MOD}) of {p2} is: {count_reachable(p2)}")
print(f"The number of reachable array (modulo {MOD}) of {p3} is: {count_reachable(p3)}")