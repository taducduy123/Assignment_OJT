# Assume that arr contains only non-negative numbers
def radix_sort(arr):
    max_digit_num = len(str(max(arr)))
    for d in range(max_digit_num):
        count_sort(arr, d)


def count_sort(arr, d):
    min_val = 0
    max_val = 9
    size = max_val - min_val + 2

    count = [0] * size
    result = [None] * len(arr)

    # Count the occurrence of each element
    for element in arr:
        count[get_ith_digit(element, d)] += 1
    # Determine the position of each after sorting
    for i in range (0, size-1):
        count[i+1] += count[i]
    # Put element in the right position
    for j in range(len(arr)-1, -1, -1):
        result[count[get_ith_digit(arr[j], d)]-1] = arr[j]
        count[get_ith_digit(arr[j], d)] -= 1
    # Copy to origin array
    for i in range(len(arr)):
        arr[i] = result[i]


def get_ith_digit(number, i):
    if i == 0:
        return number % 10
    if i > 0:
        return ((number % (10**(i+1))) - (number % (10**i))) // (10**i)
    return None


a = [123, 456, 121, 125, 300, 155, 245]
radix_sort(a)
print(a)