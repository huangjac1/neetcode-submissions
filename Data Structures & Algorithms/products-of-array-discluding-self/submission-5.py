class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] *len(nums)
        #1 1 2 8
        #48` 24  12 8
        cur = 1
        for i in range(len(nums)):
            res[i] = cur
            cur *= nums[i]
        print(res)
        cur = 1
        for j in range(len(nums)-1,-1,-1):
            res[j] *= cur
            cur *= nums[j]
        
        return res
            