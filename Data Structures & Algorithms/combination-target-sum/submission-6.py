class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []


        def bt(i,cur_sum,cur):
            if cur_sum == target:
                res.append(cur[:])
                return

                return
            if cur_sum > target or i >= len(nums):
                return
            
            cur.append(nums[i])
            bt(i,cur_sum + nums[i],cur)
            cur.pop()
            bt(i+1,cur_sum,cur)
        
        bt(0,0,[])
        return res



