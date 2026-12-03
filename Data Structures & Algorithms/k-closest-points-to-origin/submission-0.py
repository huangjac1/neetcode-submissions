class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []
        for p in points:
            x,y = p[0], p[1]
            distance = math.sqrt(x**2+y**2)
            heapq.heappush(heap,(-distance,p))
            print(heap)
            if len(heap) > k:
                heapq.heappop(heap)
        print(heap)
        for x in heap:
            res.append(x[1])
        return res