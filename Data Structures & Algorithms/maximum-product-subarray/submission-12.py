class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curmin, curmax = 1,1

        for n in nums:
            tmp = curmax
            curmax = max(curmin*n, curmax*n,n)
            curmin = min(tmp*n, curmin*n,n)
            res = max(res,curmax)

        return res