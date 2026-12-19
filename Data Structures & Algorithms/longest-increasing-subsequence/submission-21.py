class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        memo = {}
        def dfs(i):
            if i >= len(nums):
                return
            if i in memo:
                return memo[i]
            
            memo[i] = 1
            for j in range(i+1, len(nums)):
                if nums[j] > nums[i]:
                    memo[i] = max(memo[i], dfs(j) + 1)
            
            return memo[i]
        res = 0
        for i in range(len(nums)):
            res = max(dfs(i), res)
        return res