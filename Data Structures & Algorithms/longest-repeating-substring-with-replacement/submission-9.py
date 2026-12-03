class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        chars = defaultdict(int)
        longest = 0
        most_frequent = 0
        for r in range(len(s)):
            char = s[r]
            chars[char]+=1
            most_frequent = max(most_frequent, chars[char])

            while (r-l+1 - most_frequent) > k: #if characters other than most freq > k
                chars[s[l]]-=1
                l+=1
            longest = max(longest, r - l + 1)
        
        return longest

