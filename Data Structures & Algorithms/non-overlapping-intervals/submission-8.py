class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key= lambda i:i[0])
        res = 0
        prev = intervals[0][1]
        for s,e in intervals[1:]:
            if s < prev:
                res+=1
                prev = min(prev,e)
            else:
                prev = max(prev,e)

        return res