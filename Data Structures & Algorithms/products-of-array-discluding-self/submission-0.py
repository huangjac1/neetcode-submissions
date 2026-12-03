class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        prefix = 1
        for i in range (1,len(nums)):
            prefix = nums[i-1] * prefix
            res[i] = prefix
        print(res)
        postfix = 1 
        for i in range(len(nums)-1, -1, -1):
            res[i] = res[i] * postfix
            postfix *= nums[i]
        return res