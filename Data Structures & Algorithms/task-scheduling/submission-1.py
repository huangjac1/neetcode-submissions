class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        maxHeap = [-cnt for cnt in counts.values()]
        heapq.heapify(maxHeap)
        q = deque()
        res = 0
        t = 0
        while q or maxHeap:
            t+=1
            if maxHeap:
                cnt = heapq.heappop(maxHeap) + 1
                if cnt:
                    q.append((cnt, t + n))
            if q and q[0][1] == t:
                heapq.heappush(maxHeap, q.popleft()[0])
            res = t
        
        return res
        