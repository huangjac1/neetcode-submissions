class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curMax = nums[0]
        curSum = 0
        for num in nums:
            if curSum < 0:
                curSum = 0
            curSum += num
            curMax = max(curMax,curSum)
        return curMax