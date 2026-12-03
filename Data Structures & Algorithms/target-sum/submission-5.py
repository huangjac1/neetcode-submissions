class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int)
        dp[0] = 1
        print(dp)
        for i in range(len(nums)):
            newdp = defaultdict(int)
            for total, count in dp.items():
                newdp[total-nums[i]] += dp[total]
                newdp[total+nums[i]] += dp[total]
            dp = newdp
        return dp[target]
            

            