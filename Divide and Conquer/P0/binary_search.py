# Assume that arr is sorted in ascending order
def binary_search(arr, start, end, key):
    mid = (start + end) // 2
    if arr[mid] == key:
        return mid
    elif arr[mid] < key:
        return binary_search(arr, mid + 1, end, key)
    else:
        return binary_search(arr, start, mid - 1, key)


#Usage
arr = [1, 2, 3, 4, 5, 6, 6, 6, 7, 7, 8, 9, 10]
key = 6
print(binary_search(arr, 0, len(arr) - 1, key))
