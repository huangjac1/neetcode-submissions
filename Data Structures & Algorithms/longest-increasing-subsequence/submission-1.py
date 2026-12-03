class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        '''
        9 1 4 2 3 3 7
                  1 1
        '''
        dp = [1] * (len(nums)+1)
        for i in range(len(nums)-1,-1,-1):
            for j in range(i+1, len(nums)):
                if nums[j] > nums[i]:
                    dp[i] = max(dp[j]+1,dp[i])

        return max(dp)
