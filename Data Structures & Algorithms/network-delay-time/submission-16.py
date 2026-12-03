class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i:[] for i in range(n+1)}

        for u,v,t in times:
            adj[u].append((v,t))

        q = [(0,k)] #minheap
        visited = set()
        while q:
            time, node= heapq.heappop(q)
            print(q)
            if node in visited:
                continue
            
            visited.add(node)
            if len(visited) == n:
                return time
            for nei, t in adj[node]:
                if nei not in visited:
                    heapq.heappush(q,(time+t,nei))

        return -1