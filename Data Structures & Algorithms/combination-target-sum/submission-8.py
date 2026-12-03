class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def bt(i, cur, cursum):
            if cursum > target or i >= len(nums):
                return
            if cursum == target:
                res.append(cur[:])
                return
            
            cur.append(nums[i])
            bt(i,cur, cursum + nums[i])
            cur.pop()
            bt(i+1,cur,cursum)

        bt(0,[],0)

        return res