class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key = lambda i:i[0])

        hp = []
        res = {}
        i = 0
        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q:
                l,r = intervals[i]
                heapq.heappush(hp, ((r-l+1,r)))
                i+=1
            while hp and hp[0][1] < q:
                heapq.heappop(hp)
            
            res[q] = hp[0][0] if hp else -1
        
        return [res[q] for q in queries]