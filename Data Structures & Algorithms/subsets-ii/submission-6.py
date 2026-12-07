class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()

        res = []

        def bt(arr, i):
            if i >= len(nums):
                res.append(arr[:])
                return
            
            arr.append(nums[i])
            bt(arr, i+1)
            arr.pop()
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            bt(arr,i+1)
        bt([],0)
        return res