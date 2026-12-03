class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {}

        def dfs(i):
            if i >= len(s):
                return True
            if i in cache:
                return cache[i]
            res = False
            for word in wordDict:
                if len(word) + i <= len(s) and s[i:i+len(word)] == word:
                     if dfs(i+len(word)):
                        res = True
            cache[i] = res
            return res
        
        return dfs(0)