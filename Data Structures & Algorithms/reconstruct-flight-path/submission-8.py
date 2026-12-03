class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort()
        adj = {src:[] for src,dst in tickets}
        for src,dst in tickets:
            adj[src].append(dst)
        
        res = ["JFK"]
        def dfs(src):
            if len(res) == len(tickets) + 1:
                return True
            if src not in adj:
                return False
            copy = adj[src]
            for i,dst in enumerate(copy):
                res.append(dst)
                adj[src].pop(i)
                if dfs(dst):
                    return True
                res.pop()
                adj[src].insert(i, dst)
            return False
        dfs("JFK")
        return res