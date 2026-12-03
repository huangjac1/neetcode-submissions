class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        mp = Counter(nums)
        res = 0

        for n in nums:
            longest = 1
            while (n+1) in mp:
                longest+=1
                n+=1
            res = max(longest,res)
        return res