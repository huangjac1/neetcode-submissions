class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0,1
        max_profit = 0
        while r < len(prices):

            while prices[l] > prices[r]:
                l+=1
            if r != l:
                max_profit = max(max_profit, prices[r] - prices[l])
            r+=1

        return max_profit
