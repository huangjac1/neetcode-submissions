class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curMin, curMax = 1,1

        for n in nums:
            tmp = curMax * n
            curMax = max(n*curMax, n*curMin,n)
            curMin = min(n*curMin, tmp,n)
            res = max(res,curMin,curMax)

        return res