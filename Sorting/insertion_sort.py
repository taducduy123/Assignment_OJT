def insertion_sort(arr):
    if len(arr) <= 1:
        return
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while key < arr[j] and j >= 0:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

arr = [4,6,8,10,6,7,7,7,9,10,11]
insertion_sort(arr)
print(arr)