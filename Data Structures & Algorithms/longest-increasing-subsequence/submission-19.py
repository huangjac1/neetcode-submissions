class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i):

            if i in cache:
                return cache[i]
            
            LIS = 1
            for j in range(i+1, len(nums)):
                if  nums[j] > nums[i]:
                    LIS = max(LIS, dfs(j) + 1)
            cache[i] = LIS
            return cache[i]

        return max(dfs(i) for i in range(len(nums)))                 