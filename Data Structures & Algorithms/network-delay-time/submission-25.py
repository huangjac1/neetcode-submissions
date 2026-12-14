class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjlist = defaultdict(list)

        for u,v,t in times:
            adjlist[u].append((v,t))
        
        visited = set()
        minHeap = [(0,k)]
    
        while minHeap:
            for _ in range(len(minHeap)):
                time,node = heapq.heappop(minHeap)
                if node in visited:
                    continue
                visited.add(node)
                if len(visited) == n:
                    return time
                for nei, t in adjlist[node]:
                    if nei not in visited:
                        heapq.heappush(minHeap,((time + t),nei))
        
        return -1

