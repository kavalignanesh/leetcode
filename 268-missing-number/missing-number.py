from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        """Find the missing value in O(n) time and O(1) extra space."""
        missing = len(nums)
        for index, value in enumerate(nums):
            missing ^= index ^ value
        return missing
