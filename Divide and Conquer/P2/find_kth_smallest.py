from math import ceil

# The idea is based on median-finding algorithm
SUB_GROUP_SIZE = 5
def select(arr, start, end, rank):          # O(n)
    while ((end - start + 1) % SUB_GROUP_SIZE) != 0:
        for j in range(start + 1, end + 1):  # put the minimum into arr
            if arr[start] > arr[j]:
                exchange(arr, start, j)
        #If we want the minimum of arr[p:r], we’re done.
        if rank == 1:
            return arr[start]
        # Otherwise, we want the (i-1)st element of arr[p+1:r]
        start = start + 1
        rank = rank - 1

    g = (end - start + 1) // SUB_GROUP_SIZE       # number of 5-element groups
    for j in range(start, start + g):             # sort each group
        sort_sub_group(arr, j, j + g, j + 2*g, j + 3*g, j + 4*g)

    # All group medians now lie in the middle fifth of arr[p:r]
    # Find the pivot x recursively as the median of the group medians
    x = select(arr, start + 2*g, start + 3*g - 1, ceil(g/2))
    pivot = partition_around(arr, start, end, x)

    k = pivot - start + 1
    if rank == k:
        return arr[pivot]
    elif rank < k:
        return select(arr, start, pivot - 1, rank)
    else:
        return select(arr, pivot + 1, end, rank - k)


def sort_sub_group(arr, index1, index2, index3, index4, index5):            #O(1)
    temp = [arr[index1], arr[index2], arr[index3], arr[index4], arr[index5]]
    temp.sort()
    arr[index1] = temp[0]
    arr[index2] = temp[1]
    arr[index3] = temp[2]
    arr[index4] = temp[3]
    arr[index5] = temp[4]


def partition_around(arr, start, end, pivot_value):
    i = start - 1
    for j in range(start, end):
        if arr[j] <= pivot_value:
            i += 1
            exchange(arr, i, j)
    exchange(arr, i + 1, end)
    return i + 1


def exchange(arr, i, j):
    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp


#Usage
arr = [9, 9, 9, 7, 7, 7, 8, 8, 8, 5, 5, 6, 6, 4, 3, 3, 4, 1, 1, 1, 2]
k = 3
print(f"{k}th-rank number is: {select(arr, 0, len(arr) - 1, k)}")