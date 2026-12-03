class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1] * len(nums)
        right = [1] * len(nums)
        # 1 1 2 8
        #48 24 6 1
        res = [1] * len(nums)
        cur = 1
        for i in range(len(nums)):
            res[i] = cur
            cur *= nums[i]
        cur = 1
        for j in range(len(nums)-1,-1,-1):
            res[j] = res[j] * cur
            cur *= nums[j]
        return res