class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        c = set()

        l,r = 0,0
        longest = 0

        while r < len(s):
            while s[r] in c: #while we see a character we've seen before we pop from leftmost char and shift right 
                c.remove(s[l])
                l+=1

            longest = max(longest,r-l+1)
            c.add(s[r])
            r+=1
        return longest