class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i:i[0])
        res = [intervals[0]]
        for i in range(1,len(intervals)):
            prev = res[-1]
            if prev[1] >= intervals[i][0]:
                res[-1] = [min(prev[0],intervals[i][0]),max(prev[1],intervals[i][1])]
            else:
                res.append(intervals[i])
            
        return res