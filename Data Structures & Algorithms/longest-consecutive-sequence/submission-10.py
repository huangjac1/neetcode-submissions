class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        counts = Counter(nums)
        res = 0
        for n in nums:
            start = n
            cur = 1
            while counts[start-1]:
                start-=1
                cur+=1
            res = max(res, cur)
        
        return res