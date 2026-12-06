class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l,r = 0,0
        charset = set()
        while r < len(s):

            while l < r and s[r] in charset:  
                charset.remove(s[l])
                l+=1
            
            res = max(res, r - l + 1)
            charset.add(s[r])
            r+=1

        
        return res