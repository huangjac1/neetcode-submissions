class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        par = [i for i in range(len(edges) + 1)]
        rank = [1] * (len(edges) + 1)
        
        def find(n): #find the root node of given node
            res = n
            while par[res] != res:
                par[res] = par[par[res]]
                res = par[res]
            return res
        def union(n1,n2):
            p1, p2 = find(n1), find(n2) # find current parents of nodes
            if p1 == p2: #if current root parents are the same we have a cycle
                return False
            #update parents based on higher rank    
            if rank[p1] > rank[p2]: 
                par[p2] = p1 #if the rank of one node is higher than the other, the parent of the smaller node becomes the bigger one
                rank[p1] += rank[p2] #update rank , bigger node just gains the rank of the smaller
            else:
                par[p1] = p2
                rank[p2] += rank[p1]
            return True #if we updated ranks/parents then that means we did a union successfully
        for n1,n2 in edges:
            if not union(n1,n2): #if cycle or parent of n2 is already n1 then we dont union or else there would be a cycle
                return [n1,n2] #if union doesn't occur this is the edge we didnt want to add.
