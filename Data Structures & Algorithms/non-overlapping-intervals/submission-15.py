class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        '''
        2 3
        '''
        intervals.sort()
        res = 0
        prevE = intervals[0][1]

        for interval in intervals[1:]:
            if prevE <= interval[0]:
                prevE = interval[1]
                
            else:
                prevE = min(prevE, interval[1])
                res+=1
        return res

        