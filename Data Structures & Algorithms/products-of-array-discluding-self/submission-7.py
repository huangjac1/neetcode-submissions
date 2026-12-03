class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        m = 1
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = m
            m *= nums[i]
        m = 1
        for j in range(len(nums)-1,-1,-1):
            res[j]*= m
            m *= nums[j]

        return res