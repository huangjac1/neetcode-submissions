class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #use queue as sliding window
        #keep largest val in window at start of deque
        #we store indicies so when the idx of largest is < l we pop it
        #shift l whenever window reaches size k
        q = deque()
        res = []
        l = 0
        for r in range(len(nums)):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)
            if q[0] < l:
                q.popleft()
            if (r-l+1) >= k: #window is size k we take largest and shift window
                res.append(nums[q[0]])
                l+=1
            
        return res