class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curmin, curmax = 1,1

        for n in nums:
            tmp = curmin
            curmin = max(curmin*n, curmax*n,n)
            curmax = min(curmax*n, tmp*n,n)
            res = max(res,curmax,curmin)

        return res