class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = {src:[] for src,dest in tickets }
        tickets.sort() #sort tickets by lexigraphical order (letterwise)
        #create adj map
        for src,dest in tickets:
            adj[src].append(dest)
        #we always start at JFK
        res = ["JFK"]
        def dfs(src):
            #if we reach 1 + len of edges we are done because we start at jfk so itll be amount of trips + 1
            if len(res) == len(tickets)+1:
                return True
            #if src doesnt exist in the adj map we return false
            if src not in adj:
                return False
            #we keep a temp of adjlist because we are altering it in the loop
            temp = list(adj[src])
            for i,nei in enumerate(temp):
                #for every neighbor we want to remove and then add to dfs
                adj[src].pop(i)
                res.append(nei)
                #if we can get throuogh each neighbor and their neighbors add it all we just return true
                if dfs(nei):
                    return True
                #add back the original edge at original spot and remove from our res 
                # because we didn't find a correct path with that added
                adj[src].insert(i,nei)
                res.pop()

        dfs("JFK")
        return res


