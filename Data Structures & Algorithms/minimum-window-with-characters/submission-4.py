class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res, resLen = [-1,-1], float('inf')
        sChars = defaultdict(int)
        tChars = defaultdict(int)
        
        for c in t:
            tChars[c]+=1
        have, need = 0, len(tChars)    
        l = 0
        for r in range(len(s)):
            sChars[s[r]]+=1

            if s[r] in tChars and tChars[s[r]] == sChars[s[r]]: #we have all of one char that appears in t
                have+=1
            while have == need:
                if (r-l+1) < resLen:
                    resLen = r - l + 1
                    res = [l,r]
                sChars[s[l]]-=1
                if s[l] in tChars and tChars[s[l]] > sChars[s[l]]:
                    have-=1
                l+=1
        l,r = res
        print(have,need)
        return s[l:r+1] if resLen != float('inf') else ""
            