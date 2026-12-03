class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums)+1)]

        for key,val in counts.items():
            print(buckets)
            print(val)
            buckets[val].append(key)
        res = []
        for i in range(len(buckets)-1,-1,-1):
            for n in buckets[i]:
                k-=1
                res.append(n)
                if k == 0:
                    return res
        
