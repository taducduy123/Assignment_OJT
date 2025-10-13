def quick_sort(arr, start, end):
    if start < end:
        q = partition(arr, start, end)
        quick_sort(arr, start, q - 1)
        quick_sort(arr, q + 1, end)


def partition(arr, start, end):
    x = arr[end]
    i = start - 1
    for j in range(start, end):
        if arr[j] <= x:
            i = i + 1
            exchange(arr, i, j)
    exchange(arr, i + 1, end)
    return i + 1


def exchange(arr, i, j ):
    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp


# Usage
arr = [9, 9, 9, 1, 2, 5, 6, 3, 1, 9, 6, 6, 1, 2]
quick_sort(arr, 0, len(arr) - 1)
print(arr)