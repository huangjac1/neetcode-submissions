class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0, len(nums)-1
        res = nums[l]
        while l <= r:
            
            if nums[r] < nums[l]:
                res = min(res,nums[r])
            

            middle = (l+r)//2
            if nums[middle] > nums[l]:
                l+=1
            else:
                r-=1
        return res
