class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        lastUsed = {}
        for i,v in enumerate(s):
            lastUsed[v] = i
        window = end = 0
        for i, c in enumerate(s):
            window+=1
            end = max(end,lastUsed[c])
            if i == end:
                res.append(window)
                window = 0
        return res
                