class Solution:
    def checkValidString(self, s: str) -> bool:
        minPair = 0
        maxPair = 0

        for c in s:
            if c == '(':
                minPair+=1
                maxPair+=1
            elif c == ')':
                minPair-=1
                maxPair-=1
            else:
                minPair-=1
                maxPair+=1
            if maxPair < 0:
                return False
            if minPair < 0:
                minPair = 0
        
        return minPair == 0