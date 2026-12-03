class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        counts = {}
        maxf = 0 #most repeated letter in window
        left = 0

        for i in range(len(s)):
            counts[s[i]] = 1 + counts.get(s[i],0)
            maxf = max(maxf, counts[s[i]])
            while ((i - left + 1) - maxf) > k:
                counts[s[left]]-=1
                left+=1 
            res = max(res,i - left + 1)

        return res

