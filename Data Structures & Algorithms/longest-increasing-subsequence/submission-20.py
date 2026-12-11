class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i):

            if i in cache:
                return cache[i]
            
            cache[i] = 1
            for j in range(i+1, len(nums)):
                if  nums[j] > nums[i]:
                    cache[i] = max(cache[i], dfs(j) + 1)

            return cache[i]

        return max(dfs(i) for i in range(len(nums)))                 