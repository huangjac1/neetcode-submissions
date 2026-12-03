class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key = lambda i:i[0])
        res = {}
        minh = []
        i = 0
        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q:
                l,r = intervals[i]
                heapq.heappush(minh, (r-l + 1, r))
                i+=1
            while minh and minh[0][1] < q:
                heapq.heappop(minh)
            res[q] = minh[0][0] if minh else -1
            
        
        return [res[q] for q in queries]
