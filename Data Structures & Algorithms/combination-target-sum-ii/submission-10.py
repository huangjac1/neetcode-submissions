class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []

        def bt(i, arr , cur):
            if cur == target:
                res.append(arr[:])
                return
            if i >= len(candidates) or cur > target:
                return

            arr.append(candidates[i])
            bt(i+1, arr,cur+candidates[i])
            while i +1 < len(candidates) and candidates[i+1] == candidates[i]:
                i+=1
            arr.pop()
            bt(i+1, arr, cur)
        bt(0,[],0)
        return res