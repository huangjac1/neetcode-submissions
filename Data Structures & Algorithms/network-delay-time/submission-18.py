class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = collections.defaultdict(list)
        for u, v, w in times:
            edges[u].append((v, w))
        
        hp = [(0,k)]
        visited = set()
        while hp:
            time, node = heapq.heappop(hp)
            if node in visited:
                continue
            visited.add(node)
            if len(visited) == n:
                return time
            for nei, t in edges[node]:
                if nei not in visited:
                    heapq.heappush(hp, (time+t, nei))
        return -1