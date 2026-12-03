class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxp = 0
        l,r = 0,1
        while r < len(prices):

            while prices[l] > prices[r] and l < r:
                l+=1
            maxp = max(maxp, prices[r]-prices[l])
            r+=1
        return maxp