class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i,curr):
            if i == len(curr):
                res.append(curr[:])
                return
            

            for j in range(i,len(curr)):
                curr[j], curr[i] = curr[i], curr[j]
                dfs(i+1,curr)
                curr[j], curr[i] = curr[i], curr[j]

        dfs(0,nums)
        return res