class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = 0
        intervals.sort(key=lambda i:i[0])
        prevE = intervals[0][1]
        print(intervals)
        for s,e in intervals[1:]:
            if s < prevE:     
                res+=1
                prevE = min(prevE,e)
            else:
                prevE = max(prevE,e)
        return res
            