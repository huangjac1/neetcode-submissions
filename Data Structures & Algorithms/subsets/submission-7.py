class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        def bt(arr, idx):
            if idx >= len(nums):
                res.append(arr[:])
                return
           
            arr.append(nums[idx])
            bt(arr, idx+1)
            arr.pop()
            bt(arr, idx+1)

        
        bt([], 0)
        return res