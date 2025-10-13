def counting_sort(arr):
    min_val = min(arr)
    max_val = max(arr)
    size = max_val - min_val + 2

    count = [0] * size
    result = [None] * len(arr)

    # Count the occurent of each element
    for element in arr:
        count[element] += 1
    # Determine the position of each after sorting
    for i in range (0, size-1):
        count[i+1] += count[i]
    # Put element in the right position
    for j in range(len(arr)-1, -1, -1):
        result[count[arr[j]]-1] = arr[j]
        count[arr[j]] -= 1
    # Copy to origin array
    for i in range(len(arr)):
        arr[i] = result[i]

arr = [7, 2, 9, 1, 5, 8, 3, 10, 4, 6]
counting_sort(arr)
print(arr)
