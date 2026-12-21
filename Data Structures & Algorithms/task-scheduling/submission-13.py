class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        freqs = Counter(tasks)

        q = deque()
        minH = []

        for k,v in freqs.items():
            heapq.heappush(minH, -v)
        
        time = 0
        while q or minH:
            if not minH:
                time = q[0][1]
            else:
                freq = heapq.heappop(minH) + 1
                if freq:
                    q.append((freq, time + n))
            if q and q[0][1] == time:
                heapq.heappush(minH, (q.popleft()[0]))
            time+=1

        return time
