class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        def bt(arr):
            if len(arr) == len(nums):
                res.append(arr[:])
                return

            
            for j in range(len(nums)):
                if nums[j] not in arr:
                    arr.append(nums[j])
                    bt(arr)
                    arr.pop()
        bt([])
        return res