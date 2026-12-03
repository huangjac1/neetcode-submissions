class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        '''
        build dp cache to store each index of s, we mark True if up to that point we found a word in dict that fits
        we loop backwards, if we find a word that fits and is in wordDict, we mark it as True ONLY if the rest of the word
        is able to be found as well. This means we set dp[i] = dp[i + len(w)] , if dp[i+len(w)] is false then that means 
        there was a portion of s which was not in wordDict.
        '''
        dp = [False] * (len(s)+1) #we start at the index right after len(s) because at that point it is
                                   #technically wordbreakable since its empty
        dp[len(s)] = True #index to right of len to True 

        for i in range(len(s)-1,-1,-1):
            for w in wordDict:
                #if w fits in word and the word matches
                if i + len(w) <= len(s) and s[i:i+len(w)] == w: 
                    if dp[i]: #we stop searching if we already found a match
                        break
                    dp[i] = dp[i+len(w)] #set dp index of start of the previous word from the back, if its false then we cant wordbreak
        return dp[0]