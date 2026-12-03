class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        minH = r

        while l <= r:
            m = (l+r)//2    
            totalHours = 0

            for p in piles:
                totalHours+= math.ceil(float(p) / m)
            
            if totalHours <= h:
                minH = m
                r = m-1
            else:
                l = m+1
            
        return minH