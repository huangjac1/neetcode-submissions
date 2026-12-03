class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        res = r

        while l <= r:
            m = (l+r)//2
            hours = 0
            for n in piles:
                hours+= math.ceil(float(n)/m)
            
            if hours <= h:
                res = min(m,res)
                r = m-1
            else:
                l = m+1
        return res