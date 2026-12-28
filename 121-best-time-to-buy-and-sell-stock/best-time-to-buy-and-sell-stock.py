class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        """Track the lowest purchase price seen before each sale."""
        if not prices:
            return 0

        lowest = prices[0]
        best = 0
        for price in prices:
            best = max(best, price - lowest)
            lowest = min(lowest, price)
        return best
