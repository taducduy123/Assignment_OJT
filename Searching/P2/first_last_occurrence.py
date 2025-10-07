# Assume that arr is sorted in ascending order
def first_last_occurrence(arr, key):
    first_occurrence = -1
    last_occurrence = -1
    for i in range(0, len(arr), 1):
        if arr[i] == key:
            first_occurrence = i
            break;

    for i in range(len(arr)-1, -1, -1):
        if arr[i] == key:
            last_occurrence = i
            break;

    return [first_occurrence, last_occurrence]


arr = [1, 2, 3, 4, 7, 8, 8]
key = 2
print(first_last_occurrence(arr, key))
