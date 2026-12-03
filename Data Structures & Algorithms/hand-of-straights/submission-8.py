class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        h = Counter(hand)
        minHeap = []
        for c in h:
            heapq.heappush(minHeap,c)

        while minHeap:
            num = minHeap[0]
            for i in range(num, num+groupSize):
                if h[i]:
                    h[i]-=1
                print(h[i])
                if not h[i]:
                    if i != minHeap[0]:
                        return False
                    heapq.heappop(minHeap)   

        return True