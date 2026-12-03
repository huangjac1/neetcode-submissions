class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        def bt(curr,i):
            if i == len(nums):
                res.append(curr[:])
                return
            
            curr.append(nums[i])
            bt(curr,i+1)
            curr.pop()
            while i+1 < len(nums) and nums[i+1] == nums[i]:
                i+=1
            bt(curr,i+1)

        bt([],0)
        return res