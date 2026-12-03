class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0

        l,r = 0,0
        charset = set()
        while r < len(s):
            while s[r] in charset:
                charset.remove(s[l])
                l+=1
            longest = max(longest,r-l+1)
            charset.add(s[r])
            r+=1
        return longest