def merge_sort(arr, start, end):
    if start < end:
        mid = (start + end) // 2
        merge_sort(arr, start, mid)
        merge_sort(arr, mid + 1, end)
        merge(arr, start, mid, end)


def merge(arr, start, mid, end):
    size1 = mid - start + 1
    size2 = end - mid

    left = [0] * (size1 + 1)
    right = [0] * (size2 + 1)

    for i in range(size1):
        left[i] = arr[start + i]
    for j in range(size2):
        right[j] = arr[mid + 1 + j]
    left[-1] = float('inf')
    right[-1] = float('inf')

    i = 0
    j = 0
    for k in range(start, end + 1):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1


arr = [9,8,7,7,7,7,7,6,5,4,1,2,3,4,5,7,6,5,-1,-2,3,-9,10,-19]
merge_sort(arr, 0, len(arr) - 1)
print(arr)