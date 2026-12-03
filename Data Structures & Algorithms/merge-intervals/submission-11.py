class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i:i[0])
        res = [intervals[0]]

        for s,e in intervals[1:]: #go through intervals 1 -> end
            if s <= res[-1][1]: #if they overlap we merge
                mergedStart = min(res[-1][0],s)
                mergedEnd = max(res[-1][1],e)
                res[-1] = [mergedStart,mergedEnd]
            else:
                res.append([s,e])
        return res