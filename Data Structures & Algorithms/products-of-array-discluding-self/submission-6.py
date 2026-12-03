class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        1 1 2 8
              48
        '''
        res = [1] * len(nums)

        m = 1
        for i in range(len(nums)):
            res[i] = m
            m *= nums[i]
        m = 1
        for j in range(len(nums)-1,-1,-1):
            res[j] *= m
            m *= nums[j]
        return res
