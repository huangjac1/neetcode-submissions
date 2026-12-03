class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0]

        l ,r = 0, len(nums)-1

        while l <= r:
            mid = (l+r)//2
            if nums[r] > nums[mid]:
                r = mid -1
                
            else:
                l = mid + 1
            res = min(res, nums[mid])
        
        return res