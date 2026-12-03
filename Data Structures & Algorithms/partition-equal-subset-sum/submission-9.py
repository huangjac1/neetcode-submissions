class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        target = total//2
        dp = {}
        def dfs(i, total):
            if i >= len(nums):
                return total == target
            
            if (i,total) in dp:
                return dp[(i,total)]

            dp[(i,total)] = dfs(i+1, total + nums[i]) or dfs(i+1,total)

            return dp[(i,total)]

        return dfs(0,0)