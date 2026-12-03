class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        # time = target * longest combo
        # space = target * longest combo
        def bt(i, cur, cur_sum):
            if cur_sum == target:
                res.append(cur[:])
                return
            if i >= len(nums) or cur_sum > target:
                return
            
            cur.append(nums[i])
            bt(i,cur, cur_sum + nums[i])
            cur.pop()
            bt(i +1 , cur, cur_sum)
        bt(0,[],0)
        return res