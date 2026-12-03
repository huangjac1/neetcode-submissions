class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        '''
        create adjacency list for each node from list of edges
        use minHeap to have the path with the least time at the front
        #if we visited all the nodes we return the time 
        '''
        adj = {i:[] for i in range(1,n+1)}
        for u,v,t in times:
            adj[u].append((v,t))
        
        minHeap = []
        heapq.heappush(minHeap,(0,k)) #we push start node with initial time passed of 0
        visited = set() #set for all nodes

        while minHeap:
            print(minHeap)
            time, node = heapq.heappop(minHeap)
            visited.add(node)
            if len(visited) == n:
                return time
            for nei, t in adj[node]:
                if nei not in visited:
                    heapq.heappush(minHeap, (t+time, nei))

        return -1


