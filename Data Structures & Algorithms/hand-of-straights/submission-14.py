class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        if len(hand) % groupSize != 0:
            return False
        hand.sort()
        cards = Counter(hand)
        
        for n in hand:
            if cards[n]:
                for i in range(n, n+groupSize):
                    if i not in cards:
                        return False
                    else:
                        cards[i]-=1
        
        return True