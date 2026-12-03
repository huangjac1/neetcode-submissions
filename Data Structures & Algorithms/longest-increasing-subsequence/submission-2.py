class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        print(dp)
        for i in range(len(nums)-1,-1,-1):
            for j in range(i+1,len(nums)):
                print(i,j)
                if nums[j] > nums[i]:
                    dp[i] = max(dp[i],dp[j]+1)

        return max(dp)