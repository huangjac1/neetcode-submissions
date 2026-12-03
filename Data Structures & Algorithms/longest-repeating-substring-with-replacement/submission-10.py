class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        charCount = defaultdict(int)
        mostf = 0
        l = 0
        for r in range(len(s)):
            charCount[s[r]] +=1
            mostf = max(mostf, charCount[s[r]])

            while r - l + 1 - mostf > k:
                charCount[s[l]]-=1
                l+=1
            
            res = max(res, r - l + 1)
        return res