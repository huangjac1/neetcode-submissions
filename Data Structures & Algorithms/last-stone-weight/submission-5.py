class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        hp = []
        for s in stones:
            heapq.heappush(hp, -s)
        
        print(hp)
        while len(hp) > 1:
            first, second = heapq.heappop(hp), heapq.heappop(hp)
            heapq.heappush(hp, first - second)
        
        return hp[0]*-1