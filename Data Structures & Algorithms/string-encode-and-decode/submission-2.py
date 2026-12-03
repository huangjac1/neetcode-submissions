class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res+= str(len(s)) + "#" + s 
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        l = 0
        print(s)
        while l < len(s):
            j=l
            while s[j] != '#':
                j+=1
            length = int(s[l:j])
            i = j + 1
            j += length + 1
            res.append(s[i:j])
            l = j

        return res