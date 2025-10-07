# Assume that arr is sorted in ascending order
def find_key_position(arr, k):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == k:
            return mid
        elif arr[mid] < k:
            low = mid + 1
        elif arr[mid] > k:
            high = mid - 1
    return (low + high) // 2 + 1

arr = [1, 2, 3, 4, 5]
key = 3
print(find_key_position(arr, key))