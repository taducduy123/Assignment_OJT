def gcd(a, b):
    a, b = abs(a), abs(b)
    if b == 0:
        return a
    return gcd(b, a % b)


# Usage
a = 10
b = 5
print(gcd(a, b))