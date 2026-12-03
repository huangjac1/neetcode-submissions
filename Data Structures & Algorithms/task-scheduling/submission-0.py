class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        heap = [-cnt for cnt in counts.values()]
        heapq.heapify(heap)
        t = 0
        q = deque()

        while heap or q:
            t+=1

            if heap:
                count = heapq.heappop(heap) + 1
                if count:
                    q.append([count,t+n])
            if q and q[0][1] == t:
                heapq.heappush( heap, q.popleft()[0])
        return t
