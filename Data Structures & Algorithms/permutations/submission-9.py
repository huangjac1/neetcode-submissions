class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def bt(i, arr):
            if len(arr) == len(nums):
                res.append(arr[:])
                return

            
            for j in range(len(nums)):
                if nums[j] not in arr:
                    arr.append(nums[j])
                    bt(j+1, arr)
                    arr.pop()

        
        bt(0,[])
        return res