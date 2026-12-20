class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        counts = Counter(nums)
        numset = set(nums)
        res = 0
        for n in nums:
            if n-1 not in numset:
                longest = 1
                while counts[n+longest]:
                    counts[n+longest]-=1
                    longest+=1
            
                res = max(res, longest)    

                
        return res 