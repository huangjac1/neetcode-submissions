class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        1 1 2 8
                8 6

        '''
        res = [1] * len(nums)

        cur = 1
        for i in range(len(nums)):
            res[i] = cur
            cur *= nums[i]
        
        cur = 1
        for j in range(len(nums)-1,-1,-1):
            res[j] *= cur
            cur *= nums[j]
        return res