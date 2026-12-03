class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = Counter(nums) # count of each num
        longest = 0
        for n in nums:
            length = 1
            while count[n-1]:
                n-=1
                length+=1
            longest = max(longest,length)

        return longest


