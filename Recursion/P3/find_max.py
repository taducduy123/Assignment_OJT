def find_max(arr, start, end):
    if start == end:
        return arr[start]
    if start < end:
        if arr[start] > find_max(arr, start + 1, end):
            return arr[start]
        else:
            return find_max(arr, start + 1, end)


# Usage
arr = [9, 9, 9, 1, 2, 5, 6, 3, 1, 9, 6, 6, 1, 2]
print(find_max(arr, 0, len(arr) - 1))