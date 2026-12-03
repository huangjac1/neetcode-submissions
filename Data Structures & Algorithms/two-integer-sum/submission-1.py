class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counts = defaultdict(int)

        for i,n in enumerate(nums):
            if target - n in counts:
                return [counts[target-n],i]
            else:
                counts[n] = i
