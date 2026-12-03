class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort(key = lambda i:i[0] )
        res = [intervals[0]]
        print(res)
        for s,e in intervals[1:]:
            if res[-1][1] >= s:
                res[-1] = [min(s, res[-1][0]), max(e, res[-1][1])]
            
            else:
                res.append([s,e])
        return res