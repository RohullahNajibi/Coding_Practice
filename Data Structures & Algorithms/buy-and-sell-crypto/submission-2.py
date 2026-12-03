class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        for i in range(len(prices)-1):
            buy = prices[i]
            target = 0
            for j in (i+1, len(prices)):
                sell = prices[j] - buy
                if sell > target:
                    target = sell
        return target

        