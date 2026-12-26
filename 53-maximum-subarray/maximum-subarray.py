from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if not nums:
            raise ValueError("nums must contain at least one value")

        ending = best = nums[0]
        for value in nums[1:]:
            ending = max(value, ending + value)
            best = max(best, ending)
        return best
