import math

def Tim_sort(arr):
    MIN_RUN_SIZE = 4
    # Sort each run with Insertion Sort
    for start in range(0, len(arr), MIN_RUN_SIZE):
        end = min(start + MIN_RUN_SIZE - 1, len(arr) - 1)
        insertion_sort(start, end, arr)


    # Merge the sorted runs with MergeSort
    for runSize in range(MIN_RUN_SIZE, len(arr), MIN_RUN_SIZE * 2):
        for left in range(0, len(arr), runSize * 2):
            mid = left + runSize - 1
            right = min(left + 2 * runSize - 1, len(arr) - 1)
            if mid < right:
                merge(left, mid, right, arr)



def insertion_sort(start, end, arr):
    if (end - start + 1) <= 1:
        return
    for i in range(start, end+1):
        key = arr[i]
        j = i - 1
        while key < arr[j] and j >= 0:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def merge(start, mid, end, arr):
    size1 = mid - start + 1
    size2 = end - mid
    L1 = [None] * (size1 + 1)
    L2 = [None] * (size2 + 1)

    for i in range(0, size1):
        L1[i] = arr[start + i]
    for j in range(0, size2):
        L2[j] = arr[mid + j + 1]
    L1[size1] = math.inf
    L2[size2] = math.inf

    i = 0
    j = 0
    for k in range(start, end+1):
        if L1[i] <= L2[j]:
            arr[k] = L1[i]
            i = i + 1
        else:
            arr[k] = L2[j]
            j = j + 1







arr = [6, 5, 4, 3,2,1,-9,6,6,6,6,6,6,6,10,11]
# merge(0, 4, 8, arr)
# merge(0, 4, 8, arr)
Tim_sort(arr)
print(arr)