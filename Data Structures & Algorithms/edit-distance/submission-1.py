class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [[float('inf')] * (len(word2)+1) for _ in range(len(word1)+1)]


        for i in range(len(word2)+1):
            dp[len(word1)][i] = len(word2)-i
        for j in range(len(word1)+1):
            dp[j][len(word2)] = len(word1)-j
        
        for r in range(len(word1)-1,-1,-1):
            for c in range(len(word2)-1,-1,-1):
                if word1[r] == word2[c]:
                    dp[r][c] = dp[r+1][c+1]
                else:
                    dp[r][c] = min(dp[r][c+1],dp[r+1][c],dp[r+1][c+1]) + 1
        
        return dp[0][0]
