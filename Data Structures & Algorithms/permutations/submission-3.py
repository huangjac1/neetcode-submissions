class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        count = Counter(nums)
        res =[]
        def bt(curr):
            if len(curr) == len(nums):
                res.append(curr[:])
            
            for c in count:
                if count[c] > 0:
                    count[c] -=1
                    curr.append(c)
                    bt(curr)
                    count[c] +=1
                    curr.pop()
        bt([])

        return res