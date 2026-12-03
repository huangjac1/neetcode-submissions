class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        dp = {}
        def dfs(i, total):
            if i >= len(nums):
                return total
            if (i,total) in dp:
                return dp[(i,total)]
            dp[(i,total)] = max(dfs(i+2,total + nums[i]), dfs(i+1,total))
            return dp[(i,total)]

        return dfs(0,0)