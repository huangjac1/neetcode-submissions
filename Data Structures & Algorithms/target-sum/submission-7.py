class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}


        def findWays(i, curSum):
            if i >= len(nums):
                return 1 if curSum == target else 0
            
            if (i, curSum) in cache:
                return cache[(i,curSum)]

            cache[(i,curSum)] = findWays(i+1, curSum - nums[i]) + findWays(i+1, curSum + nums[i])
            return cache[(i,curSum)]
        
        return findWays(0,0)