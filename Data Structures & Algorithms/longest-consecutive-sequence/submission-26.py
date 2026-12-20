class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        counts = Counter(nums)

        res = 0
        for n in nums:
            if counts[n-1] == 0:
                longest = 1
                while counts[n+longest]:
                    counts[n+longest]-=1
                    longest+=1
            
                res = max(res, longest)    

                
        return res 