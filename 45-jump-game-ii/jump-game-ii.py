class Solution:
    def jump(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0

        jumps = 0
        boundary = 0
        farthest = 0
        for index in range(len(nums) - 1):
            farthest = max(farthest, index + nums[index])
            if index == boundary:
                if farthest <= boundary:
                    raise ValueError("The final index is unreachable")
                jumps += 1
                boundary = farthest
                if boundary >= len(nums) - 1:
                    return jumps
        return jumps
