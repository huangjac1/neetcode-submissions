class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key = lambda i:i[0])
        res = 0
        prevE = intervals[0][1]

        for s,e in intervals[1:]:
            if s < prevE:
                res+=1
                prevE = min(e,prevE)
            else:
                prevE = e
        
        return res