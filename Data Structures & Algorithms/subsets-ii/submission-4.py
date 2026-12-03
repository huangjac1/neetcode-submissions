class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        #each idx we can take or not take 2^nlogn
        res = []
        nums.sort()

        def bt(i,cur):
            if i >= len(nums):
                res.append(cur[:])
                return
            
            cur.append(nums[i])
            bt(i+1,cur)
            cur.pop()

            while i + 1 < len(nums) and nums[i+1] == nums[i]:
                i+=1
            bt(i+1, cur)

        bt(0,[])
        return res