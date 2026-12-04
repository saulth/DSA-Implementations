# Time complexity O(n)
# Space complexity O(n)

def two_sum(nums: list[int], target: int) -> list[int]:
    hash_map = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in hash_map:
            return [hash_map[complement], i]
        hash_map[num] = i
    return []

print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3,2,4], 6))