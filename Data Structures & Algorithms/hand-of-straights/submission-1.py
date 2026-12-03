class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)
        h = []
        for n in count:
            heapq.heappush(h,n)
        while h:
            num = h[0]
            for i in range(num,num+groupSize):
                if not count[i]:
                    return False
                count[i]-=1
                if not count[i]:
                    if i != h[0]:
                        return False
                    heapq.heappop(h)

        return True