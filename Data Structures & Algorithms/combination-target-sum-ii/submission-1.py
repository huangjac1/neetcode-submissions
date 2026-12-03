class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dfs(i,combo):
            if sum(combo) == target:
                res.append(combo.copy())
                return
            if sum(combo) > target or i == len(candidates):
                return
            
            #we take current candidate 
            combo.append(candidates[i])
            dfs(i+1, combo)
            combo.pop() # undo our take and move forward

            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i+=1
            dfs(i+1,combo)


        dfs(0,[])
        return res
