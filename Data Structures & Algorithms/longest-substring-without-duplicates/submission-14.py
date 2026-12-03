class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l = r = 0
        substr = set()
        while r < len(s):
            while s[r] in substr:
                substr.remove(s[l])
                l+=1
            
            substr.add(s[r])
            res = max(res, r - l + 1)
            r+=1
        return res
