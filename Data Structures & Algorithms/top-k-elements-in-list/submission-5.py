class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        frequencies = [[] for _ in range(len(nums)+1)]
        counts = Counter(nums)

        for num,freq in counts.items():
            frequencies[freq].append(num)
        
        res = []
        for i in range(len(frequencies)-1,-1,-1):
            for n in frequencies[i]:
                res.append(n)
                if len(res) == k:
                    return res