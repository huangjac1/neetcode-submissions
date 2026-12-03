class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        maxHeap = []
        freqs = Counter(tasks)
        for f in freqs.values():
            heapq.heappush(maxHeap, -f)
        
        time = 0
        queue = deque()

        while maxHeap or queue:
            if not maxHeap:
                time = queue[0][1]

            else:
                freq = 1 + heapq.heappop(maxHeap)
                if freq:
                    queue.append((freq,time+n))
            if queue and queue[0][1] == time:
                heapq.heappush(maxHeap, queue.popleft()[0])
            time+=1
        return time