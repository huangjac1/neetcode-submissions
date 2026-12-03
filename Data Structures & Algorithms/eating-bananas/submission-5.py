class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        minSpeed = r

        while l <= r:
            speed = (l+r)//2    
            totalHours = 0

            for p in piles:
                totalHours+= math.ceil(float(p) / speed) #total time it takes to eat all piles at this speed
            
            if totalHours <= h: #if the total time is already less than the max of h then we try to see if she can eat slower
                minSpeed = speed 
                r = speed-1
            else: #if we cant finish in alloted time then we have to eat faster
                l = speed+1
            
        return minSpeed