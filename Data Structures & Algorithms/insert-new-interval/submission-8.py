class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i,interval in enumerate(intervals):
            if newInterval[1] < interval[0]:
                res.append(newInterval)
                return res + intervals[i:]
            elif newInterval[0] <= interval[1]:
                newInterval = [min(newInterval[0],interval[0]),max(interval[1],newInterval[1])]
            else:
                res.append(interval)
        res.append(newInterval)
        return res