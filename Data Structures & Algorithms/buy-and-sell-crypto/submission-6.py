class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprof = 0
        l,r = 0,0
        while r < len(prices):

            while l < r and prices[l] > prices[r]:
                l+=1
            
            maxprof = max(maxprof, prices[r] - prices[l])
            r+=1
        
        return maxprof
