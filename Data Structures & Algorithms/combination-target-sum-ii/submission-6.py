class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []

        def bt(i, cur, cur_sum):
            if cur_sum == target:
                res.append(cur[:])
                return
            if cur_sum > target or i >= len(candidates):
                return 
            
            cur.append(candidates[i])
            bt(i+1, cur, cur_sum+candidates[i])
            cur.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i+=1
            bt(i+1,cur,cur_sum)
        
        bt(0,[],0)
        return res