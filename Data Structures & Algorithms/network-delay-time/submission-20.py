class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u,v,t in times:
            adj[u].append((v,t))
        visited = set()
        minH = []
        heapq.heappush(minH, (0,k))

        while minH:
            cur_time, node = heapq.heappop(minH)
            if node in visited:
                continue
            visited.add(node)
            if len(visited) == n:
                return cur_time
            
            for nei, t in adj[node]:
                if nei not in visited:
                    heapq.heappush(minH, (cur_time + t,nei))
        return -1