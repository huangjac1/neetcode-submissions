class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i,curr):
            if i == len(nums):
                res.append(curr[:])
                return
            
            for j in range(i,len(nums)):
                curr[i], curr[j] = curr[j], curr[i]
                dfs(i+1, curr)
                curr[i], curr[j] = curr[j], curr[i]

            
        dfs(0,nums)
        return res