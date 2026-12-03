class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curMin, curMax = 1,1
        res = nums[0]
        for n in nums:
            print(curMax,curMin)
            temp = curMax * n
            curMax = max(curMax *n, curMin * n, n)
            curMin = min(temp, curMin * n,n)
            res = max(curMax,curMin,res)
        return res