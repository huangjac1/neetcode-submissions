class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = float('inf')

        l,r = 0, len(nums)-1

        while l <= r:
            
            m = (l+r)//2
            print(l,r,m)
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m - 1
            res = min(nums[m],res)

        return res
