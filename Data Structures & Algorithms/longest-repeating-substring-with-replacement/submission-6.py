class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,r = 0,0
        charCount = defaultdict(int)
        mostf = 0
        longest = 0
        while r < len(s):
            charCount[s[r]]+=1 #increment count of this letter
            mostf = max(mostf, charCount[s[r]]) #update most frequent letter in current window

            if (r - l + 1) - mostf > k:
                charCount[s[l]]-=1
                l+=1
            longest = max(longest,r-l+1)
            r+=1

        return longest
