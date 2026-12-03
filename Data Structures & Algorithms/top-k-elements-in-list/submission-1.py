class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)] #bc if something appears it cant be 0
        count = {}
        res = []
        for n in nums:
            count[n] = count.get(n,0) + 1
        for t,v in count.items():
            print(v)
            freq[v].append(t)
        for i in range(len(freq)-1,0,-1):
            length = len(freq[i])
            for j in range(length):
                if len(res) == k:
                    break
                res.append(freq[i][j])
        return res
