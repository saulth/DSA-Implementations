# Time complexity O(log n)
# Space complexity O(1)

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:
def isBadVersion(num):
    pass

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        first_bad = n
        while left < right:
            mid = (right + left) // 2
            if isBadVersion(mid):
                first_bad = mid
                right = mid
            else:
                left = mid + 1
        return first_bad