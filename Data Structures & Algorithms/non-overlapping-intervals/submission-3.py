class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda i:i[0])
        res = 0
        print(intervals)
        prev = intervals[0][1]
        for s,e in intervals[1:]:
            if s >= prev:
                prev = e
            else:
                res+=1
                prev = min(prev,e)
        return res