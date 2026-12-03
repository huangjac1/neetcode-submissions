class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        heap = []
        for n in counts.keys():
            heapq.heappush(heap,(counts[n],n))
            if len(heap) > k:
                heapq.heappop(heap)
        res = []
        for i in range(len(heap)):
            res.append(heap[i][1])

        return res