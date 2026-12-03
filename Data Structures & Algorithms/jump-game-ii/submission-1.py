class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        l = 0
        while l < len(nums) - 1:
            farthest = 0
            for i in range(nums[l]):
                if l+i < len(nums):
                    farthest = max(farthest,nums[l+i])
            l+=farthest
            res+=1
        return res 