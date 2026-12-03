class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i:[] for i in range(1,n+1)} #1-n+1 because thew nodes are 1 indexed
        print(adj)
        for u,v,t in times: #add all the nodes and where they go to + time it takes to get there
            adj[u].append((v,t))

        minHeap = []
        #add start node to heap
        heapq.heappush(minHeap,(0,k))
        visited = set()
        
        while minHeap:
            t,x = heapq.heappop(minHeap) #get the node num and the time at that node
            visited.add(x)
            if len(visited) == n: #if we already visited all the nodes once we just return t
                return t
            for v,t1 in adj[x]: #for all outgoing edges 
                if v not in visited: #if we havent been to this node yet we push it onto heap
                    heapq.heappush(minHeap,(t+t1,v)) #we add destination node and total time after getting there
                    
        #if we reach this that means there was some node that never got reached
        return -1


