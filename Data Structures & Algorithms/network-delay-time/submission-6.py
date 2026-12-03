class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i:[] for i in range(1,n+1)}
        print(adj)
        for u,v,t in times:
            adj[u].append((v,t))

        minHeap = []
        #add start node to heap
        heapq.heappush(minHeap,(0,k))
        visited = set()
        
        while minHeap:
            print(minHeap)
            t,x = heapq.heappop(minHeap) #get the node num and the time at that node
            visited.add(x)
            if len(visited) == n: #if we already visited all the nodes we just return t
                return t
            if x not in adj:
                return -1
            for v,t1 in adj[x]: #for all outgoing edges 
                if v in visited:
                    continue
                heapq.heappush(minHeap,(t+t1,v)) #we add destination node and total time after getting there

        return -1


