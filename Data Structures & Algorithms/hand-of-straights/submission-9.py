class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        counts = Counter(hand)
        minHeap = []
        for c in counts:
            heapq.heappush(minHeap,c)

        while minHeap:
            start = minHeap[0]
            for i in range(start,start+groupSize):
                if i not in counts:
                    return False
                counts[i]-=1
                if counts[i] == 0:
                    if i != minHeap[0]:
                        return False
                    heapq.heappop(minHeap)

        return True