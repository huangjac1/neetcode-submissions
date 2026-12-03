class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        if len(hand) % groupSize != 0:
            return False
        
        cardCounts = Counter(hand)

        for card in hand:
            start = card
            while cardCounts[start-1]:
                start-=1
            while start <= card:
                if cardCounts[start]:
                    for i in range(start,start+groupSize):
                        if not cardCounts[i]:
                            return False
                        else:
                            cardCounts[i]-=1
                start+=1

        return True
