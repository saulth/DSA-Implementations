# Time complexity O(n)
# Space complexity O(k)

def maximum_subarray_sum(nums: list[int], k: int) -> int:
    seen = set()
    window_sum = 0
    max_sum = 0
    left = 0

    for right in range(len(nums)):
        while nums[right] in seen:
            seen.remove(nums[left])
            window_sum -= nums[left]
            left += 1

        seen.add(nums[right])
        window_sum += nums[right]

        if right - left + 1 == k:
            max_sum = max(max_sum, window_sum)

            window_sum -= nums[left]
            seen.remove(nums[left])
            left += 1
    return max_sum

print(maximum_subarray_sum([1,5,4,2,9,9,9], 3))
print(maximum_subarray_sum([4,4,4], 3))
print(maximum_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4], 4))