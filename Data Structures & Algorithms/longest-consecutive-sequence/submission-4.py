class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        mp = Counter(nums)
        res = 0

        for n in nums:
            count = 1
            while (n-1) in mp:
                n-=1
                count+=1
            res = max(count,res)
        return res