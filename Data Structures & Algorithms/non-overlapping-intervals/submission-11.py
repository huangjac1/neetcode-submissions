class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key= lambda i:i[0])
        res = 0
        cur = intervals[0][1]

        for s,e in intervals[1:]:
            if cur <= s:
                cur = e
            else:
                cur = min(e,cur)
                res+=1
        
        return res