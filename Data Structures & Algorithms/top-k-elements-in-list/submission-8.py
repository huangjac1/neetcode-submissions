class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums))] 

        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        for key,v in freq.items():
            buckets[v-1].append(key)
        
        res = []
        for i in range(len(buckets)-1,-1,-1):
            while len(res) != k and buckets[i]:
                p = buckets[i].pop()
                res.append(p)

        return res
                
