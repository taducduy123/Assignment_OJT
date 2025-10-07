def solution(nums):
    unique_triplets = set()
    for i in range(len(nums)):
        target = -nums[i]
        hash_table = set()
        for j in range(i+1, len(nums)):
            need = target - nums[j]
            if need in hash_table:
                triplet = sorted([nums[i], nums[j], need])
                unique_triplets.add(tuple(triplet))
            else:
                hash_table.add(nums[j])
    return [list(t) for t in unique_triplets]


nums = [-1, 0, 1, 2, -1, -4]
print(solution(nums))


