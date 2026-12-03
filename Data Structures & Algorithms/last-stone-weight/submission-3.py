class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        ans = []
        for stone in stones:
            heapq.heappush(ans,-stone)
        print(ans)
        while len(ans) > 1:
            stone1 = -heapq.heappop(ans)
            stone2 = -heapq.heappop(ans)
            print(stone1,stone2)
            if stone2 > stone1 or stone1> stone2:
                newStone = abs(stone1-stone2)
                heapq.heappush(ans,-newStone)
        
        if ans:
            return abs(heapq.heappop(ans))
        else:
            return 0

