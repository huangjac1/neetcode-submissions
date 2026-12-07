class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        

        res = []

        def bt(arr, cur, idx):
            if cur > target or idx >= len(nums):
                return
            if cur == target:
                res.append(arr[:])
                return
            
            
            
            arr.append(nums[idx])
            bt(arr, cur + nums[idx], idx)
            arr.pop()
            bt(arr, cur, idx+1 )

        bt([],0,0)
        return res