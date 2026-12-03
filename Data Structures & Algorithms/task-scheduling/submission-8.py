class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0
        maxHeap = []
        q = deque()
        freqs = Counter(tasks)
        for freq in freqs.values():
            heapq.heappush(maxHeap, -freq)
        

        while q or maxHeap:

            if not maxHeap:
                time = q[0][1]
            else:
                cnt = heapq.heappop(maxHeap) + 1
                if cnt:
                    q.append((cnt, time+n))
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
            time+=1
        return time
