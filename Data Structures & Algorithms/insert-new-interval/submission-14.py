class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i in range(len(intervals)):

            # if new interval is before cur interval and not overlapping
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:] #we add interval and all intervals after
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            else: #overlap
                newInterval = [
                        min(newInterval[0], intervals[i][0]),
                        max(newInterval[1], intervals[i][1]),
                    ]
        res.append(newInterval)
        return res