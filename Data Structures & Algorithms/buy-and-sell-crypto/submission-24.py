class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        profit = 0
        i = 0
        while i < len(prices)-1:
            if prices[r] < prices[l]:
                l = r
            elif prices[r] - prices[l] > profit:
                profit = prices[r] - prices[l]
            r += 1
            i += 1
        return profit