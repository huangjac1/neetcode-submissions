class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_Count = Counter(tasks)
        maxHeap = [] #max bc we want to start with most freq tasks
        for freq in task_Count.values():
            heapq.heappush(maxHeap, -freq)
        q = deque()
        time = 0
        while maxHeap or q:
            if maxHeap:
                nextCycle = heapq.heappop(maxHeap)
                if nextCycle + 1 != 0:
                    q.append((nextCycle+1,time+n))
            else:
                time = q[0][1]
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
            time+=1
        return time