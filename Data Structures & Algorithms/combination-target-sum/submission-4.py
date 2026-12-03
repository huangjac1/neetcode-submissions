class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i,cur,curTotal):
            if curTotal == target:
                res.append(cur[:])
                return
            if i == len(nums) or curTotal > target:
                return

            cur.append(nums[i])
            dfs(i,cur,curTotal+nums[i])
            cur.pop()
            dfs(i+1,cur,curTotal)
            
        
        dfs(0,[],0)
        return res