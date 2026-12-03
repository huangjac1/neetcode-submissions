class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        least = 1
        most = 1

        for n in nums:
            temp = most * n
            most = max(most * n,least *n, n)
            least = min(least * n, temp,n)
            res = max(res,most,least)
        return res
            
            