class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]: #new interval ends before the first starts so we just insert at the beginning
                res.append(newInterval) #add to res
                return res + intervals[i:]#add rest of intervals
            elif newInterval[0] > intervals[i][1]:#new interval doesnt overlap with curr but might interlap later
                res.append(intervals[i])#add current one
            else: #anything else means there is overlap
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1]),
                ]
        res.append(newInterval)#if the interval is after everything in the list we wouldlve reached this point so we just add to the end
        return res
