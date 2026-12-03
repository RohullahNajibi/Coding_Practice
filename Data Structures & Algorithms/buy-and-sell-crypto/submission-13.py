class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #target = 0
        #for i in range(len(prices)):
        #    buy = prices[i]
        #    for j in range(i+1, len(prices)):
        #        sell = prices[j] - buy
        #        if sell > target:
        #            target = sell
        #return target

        l, r = 0, 1
        profit = 0
        while r < len(prices):
            if prices[l] > prices[r]:
                l += 1
                r += 1
            if prices[r] - prices[l] > profit:
                profit = prices[r] - prices[l]
            r += 1
        return profit

        