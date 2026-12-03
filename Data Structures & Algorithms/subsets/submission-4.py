class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.res = []


        def bt(i , cur):
            if i == len(nums):
                self.res.append(cur[:])
                return

            cur.append(nums[i])
            bt(i+1, cur)
            cur.pop()
            bt(i+1, cur)
        bt(0,[])
        return self.res