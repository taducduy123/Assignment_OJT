def product(a, b):
    if b < 0:
        return -product(a, -b)
    if b == 0:
        return 0
    return a + product(a, b - 1)


# Usage
a = 10
b = -5
print(product(a, b))