class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i:i[0])
        res = []
        for s,e in intervals:
            if res and s <= res[-1][1]:
                res[-1][1] = max(e,res[-1][1])

            else:
                res.append([s,e])
        return res