class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        #Maxheap for most frequent tasks
        frequencies = Counter(tasks)
        maxHeap = []
        for freq in frequencies.values():
            heapq.heappush(maxHeap, -freq)
        
        queue = deque()
        time = 0
        while maxHeap or queue:

            if not maxHeap:
                time = queue[0][1]
            else:
                cnt = heapq.heappop(maxHeap) + 1
                if cnt:
                    queue.append((cnt, time + n))
            if queue and queue[0][1] == time:
                heapq.heappush(maxHeap, queue.popleft()[0])
            
            time+=1
        
        return time

