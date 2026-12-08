class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freqs = Counter(tasks)
        maxH = []
        for f in freqs.values():
            heapq.heappush(maxH, -f)

        queue =deque()
        time = 0

        while queue or maxH:
            if not maxH:
                time = queue[0][1]
            else:
                freq = heapq.heappop(maxH)+1
                if freq:
                    queue.append((freq, time + n))
            if queue and queue[0][1] == time:
                heapq.heappush(maxH, queue.popleft()[0])
            time+=1

        
        return time