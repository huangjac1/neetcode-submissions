class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        print(candidates)
        def dfs(i,combo):
            if sum(combo) == target:
                res.append(combo.copy())
                return
            for j in range(i,len(candidates)):
                
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                if sum(combo) + candidates[j] > target:
                    break
                combo.append(candidates[j])
                print(combo)
                dfs(j+1,combo)
                combo.pop()

        dfs(0,[])
        return res
