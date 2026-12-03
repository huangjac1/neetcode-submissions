class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = Counter(nums)
        res = 0
        for n in nums:
            cur = 1
            curnum = n
            while curnum+1 in count:
                cur+=1
                curnum+=1
                count[n+1]-=1
            res = max(cur,res)
        return res