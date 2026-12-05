class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        res = max(piles)

        while l <= r:
            speed = (l+r)//2
            totaltime = 0
            for p in piles:
               totaltime += math.ceil(float(p)/ speed)

            if totaltime <= h:
                res = min(res, speed)
                r = speed-1
            else:
                l = speed+1
        
        return res




