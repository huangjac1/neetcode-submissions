class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        sizes, res = [], []
        for s in strs:
            sizes.append(len(s))
        for sz in sizes:
            res.append(str(sz))
            res.append(',')
        res.append('#')
        res.extend(strs)
        return ''.join(res)
    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        sizes = []
        l = 0
        while s[l] != '#':
            r = l
            while s[r] != ',':
                r+=1
            sizes.append(int(s[l:r]))
            l = r + 1
        l +=1

        res = []
        for sz in sizes:
            res.append(s[l:l+sz])
            l += sz
        return res