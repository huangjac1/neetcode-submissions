class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res+=  str(len(word)) + '#'  + word
        return res

    def decode(self, s: str) -> List[str]:
        print(s)
        res = []
        r = 0
        while r < len(s):
            l = r
            while s[l] != '#':
                l+=1
            length = int(s[r:l])
            l = l+1
            res.append(s[l:l+length])
            r = l + length 
        
        return res