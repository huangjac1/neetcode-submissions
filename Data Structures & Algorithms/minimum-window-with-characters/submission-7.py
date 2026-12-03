class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        res,reslen = [-1,-1],float('inf')
        countT,window = Counter(t), defaultdict(int)
        have,need = 0, len(countT)
        l = 0
        for r in range(len(s)):
            char = s[r]
            window[char]+=1
            if char in countT and window[char] == countT[char]:
                have+=1
            
            while have == need:
                if (r-l+1) < reslen:
                    reslen = r - l + 1
                    res = [l,r]
                window[s[l]]-=1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have-=1
                l+=1
        l,r = res

        return s[l:r+1] if reslen != float('inf') else ""
            
