class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:len(intervals)]
            elif newInterval[0] <= intervals[i][1]:
                newStart = min(newInterval[0],intervals[i][0])
                newEnd = max(newInterval[1],intervals[i][1])
                newInterval = [newStart,newEnd]
            else:
                res.append(intervals[i])
        res.append(newInterval)
        return res