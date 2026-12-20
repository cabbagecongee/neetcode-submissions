class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_b = 100000000000000

        for price in prices:
            min_b = min(min_b, price)
            max_profit = max(max_profit, price - min_b)
        return max_profit