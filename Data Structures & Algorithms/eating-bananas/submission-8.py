class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        res = hi

        while lo <= hi:
            speed = (hi+lo)//2
            curr_time = 0
            for p in piles:
                curr_time += math.ceil(float(p)/speed)
            
            if curr_time <= h:
                res = speed
                hi = speed - 1
            else:
                lo = speed + 1
        
        return res
