class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums)+1)] 

        freqs = Counter(nums)

        for key,v in freqs.items():
            buckets[v].append(key)
        
        res = []
        for i in range(len(buckets)-1,-1,-1):
            for j in range(len(buckets[i])-1,-1,-1):
                res.append(buckets[i][j])
                if len(res) == k:
                    return res
                
        return -1