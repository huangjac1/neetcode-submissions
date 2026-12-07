class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []

        def bt(arr, cur, idx):
            
            
            if cur == target:
                res.append(arr[:])
                return
            if idx >= len(candidates) or cur > target:
                return
            arr.append(candidates[idx])
            bt(arr, cur + candidates[idx], idx+1)
            arr.pop()
            
            while idx+1 < len(candidates) and candidates[idx] == candidates[idx+1]:
                idx+=1 
            bt(arr, cur, idx+1)
        
        bt([],0,0)
    
        return res