class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freqs = Counter(tasks)
        maxH = []
        for v in freqs.values():
            heapq.heappush(maxH, -v)
        
        q = deque()
        time = 0
        while maxH or q:
            if not maxH:
                time = q[0][1]
            else:
                freq = heapq.heappop(maxH)+1
                if abs(freq) > 0:
                    q.append((freq, time+n))
            if q and q[0][1] == time:
                heapq.heappush(maxH, q.popleft()[0])
            time+=1
        return time