def selection_sort(arr):
    for i in range(len(arr)):
        min_val = arr[i]
        min_index = i
        for j in range(i+1, len(arr)):
            if arr[j] < min_val:
                min_val = arr[j]
                min_index = j
        exchange(arr, i, min_index)

def exchange(arr, i, j):
    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp

arr = [4,6,8,10,6,7,7,7,9,10,11]
selection_sort(arr)
print(arr)