class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False

        dp = {}
        def dfs(i, curSum):
            if i >= len(nums):
                return curSum == sum(nums)//2
            if (i,curSum) in dp:
                return dp[(i,curSum)]

            dp[(i,curSum)] = dfs(i+1, curSum) or dfs(i+1,curSum + nums[i])
            return dp[(i,curSum)]

        return dfs(0,0)