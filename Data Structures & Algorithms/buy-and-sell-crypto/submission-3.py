class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        for i in range(len(prices)):
            buy = prices[i]
            target = 0
            for j in range(i+1, len(prices)):
                sell = prices[j] - buy
                if sell > target:
                    target = sell
        return target

        