class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.hp = []
        for n in nums:
            heapq.heappush(self.hp, n)
        self.k = k
        

    def add(self, val: int) -> int:

        heapq.heappush(self.hp, val)
        while len(self.hp) > self.k:
            heapq.heappop(self.hp)
        
        return self.hp[0]

        
