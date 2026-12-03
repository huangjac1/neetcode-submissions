class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        res = r

        while l <= r:
            middle = (l+r)//2
            time = 0
            #find total time at speed middle
            for p in piles:
                time += math.ceil(float(p)/middle) #we take ciel of time because she can only eat 1 pile per hour
            if time <= h:
                res = middle
                r = middle-1
            else:
                l = middle+1
        return res


