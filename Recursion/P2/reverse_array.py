def reverse_array(arr, i, j):
    if i >= j:
        return
    arr[i], arr[j] = arr[j], arr[i]
    reverse_array(arr, i + 1, j - 1)


# Usage
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
reverse_array(arr, 0, len(arr) - 1)
print(arr)

