class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)

        q = deque()
        maxh = []

        for v in freq.values():
            heapq.heappush(maxh,-v)
        time = 0
        while maxh or q:
            if not maxh:
                time = q[0][1]
            else:
                freq = heapq.heappop(maxh)+1
                if freq:
                    q.append((freq, time + n))
            if q and q[0][1] == time:
                heapq.heappush(maxh, q.popleft()[0])
            time+=1

        return time

