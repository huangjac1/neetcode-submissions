class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        return max(self.robbed(nums[1:]),self.robbed(nums[:-1]))
    def robbed(self,ints):
        if not ints:
            return 0
        if len(ints)==1:
            return ints[0]
        dp = [0] * len(ints)
        dp[0] = ints[0]
        dp[1] = max(ints[1],ints[0])
        for i in range(2,len(ints)):
            dp[i] = max(dp[i-2] + ints[i], dp[i-1])

        return dp[-1]   
        