class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        '''
        deq = 1 2 3 
        res = [2, ]
        '''
        deq = deque()
        res = []
        l,r = 0,0

        while r < len(nums):
            while deq and nums[deq[-1]] < nums[r]:
                deq.pop()
            deq.append(r)
            if l > deq[0]: #if left is past the index of deq we have to remove it its out of bounds of our window
                deq.popleft()
            if (r+1) >= k: #if we shift windows next iteration we add current max
                res.append(nums[deq[0]])
                l+=1
            r+=1
        return res