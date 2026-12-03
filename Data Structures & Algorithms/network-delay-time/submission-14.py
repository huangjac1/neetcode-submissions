class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = collections.defaultdict(list)
        for u,v,t in times:
            adj[u].append((v,t))
        q = []
        visited = set()
        heapq.heappush(q,(0,k))
        time = 0
        while q:
            t, node  = heapq.heappop(q)
            if node in visited:
                continue
            visited.add(node)
            time = t
            for n1,t1 in adj[node]:
                if n1 not in visited:
                    heapq.heappush(q,(t+t1,n1))
        return time if len(visited) == n else -1
