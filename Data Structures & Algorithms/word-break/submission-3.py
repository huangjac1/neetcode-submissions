class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s)+1)
        dp[len(s)] = True
        for i in range(len(s)-1,-1,-1):
            for w in wordDict:
                if dp[i]:
                    break
                if len(w) + i <= len(s) and s[i:len(w) + i] == w:
                    dp[i] = dp[len(w)+i]
        print(dp)
        return dp[0]