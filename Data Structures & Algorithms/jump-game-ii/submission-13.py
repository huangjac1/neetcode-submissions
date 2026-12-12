class Solution:
    def jump(self, nums: List[int]) -> int:
        
        res = 0
        l = 0
        while l < len(nums)-1:
            farthest = 0
            for j in range(l+1):
                farthest = max(farthest, j + nums[j])
            l = farthest
            res +=1
        
        return res
