class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        maxf = 0
        charCount = defaultdict(int)
        for r in range(len(s)):
            char = s[r]
            charCount[char]+=1
            maxf = max(maxf,charCount[char])

            while (r-l+1 - maxf) > k:
                charCount[s[l]]-=1
                l+=1

            longest = max(longest, r - l + 1)
        return longest