class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        maxHeap = [-cnt for cnt in counts.values()]
        heapq.heapify(maxHeap)
        q = deque()
        
        t = 0
        while q or maxHeap:
            t+=1
            if maxHeap:
                cnt = heapq.heappop(maxHeap) + 1
                if cnt != 0:
                    q.append((cnt, t + n))
            if q and q[0][1] == t:
                heapq.heappush(maxHeap, q.popleft()[0])
            
        
        return t
        