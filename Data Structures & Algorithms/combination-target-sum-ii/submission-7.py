class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []

        def bt(i, cur, cursum):
            if cursum == target:
                res.append(cur[:])
                return
            if i >= len(candidates) or cursum >= target:
                return
            
            cur.append(candidates[i])
            bt(i+1, cur, cursum+candidates[i])
            cur.pop()

            while i+1 < len(candidates) and candidates[i+1] == candidates[i]:
                i+=1
            bt(i+1,cur,cursum)

        bt(0,[],0)

        return res