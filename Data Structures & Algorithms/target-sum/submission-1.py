class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        '''
        create lookup table for sums and indexes
        '''
        dp = [defaultdict(int) for _ in range(len(nums)+1)] # +1 for the sum of 0 basecase
        dp[0][0] = 1 #row is index of nums, col is sum at that point

        for i in range(len(nums)):
            for j, counts in dp[i].items():
                dp[i+1][(j + nums[i])] += counts
                dp[i+1][(j - nums[i])] += counts
        
        return dp[len(nums)][target]