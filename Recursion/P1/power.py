def power(a, b):
    if b == 0:
        return 1
    elif b > 0:
        return a * power(a, b - 1)
    else:
        return a / power(a, b - 1)


a = 10
b = 5
print(power(a, b))