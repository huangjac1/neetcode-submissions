class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        we sort to simplify our start point and we know everything to the right will <=
        if nums[i] >= 0 break bc its not possible
        if nums[i+1] = nums[i] we move forward bc its a dupe
        start j at i + 1 and k at len(nums)-1, move them inwards to find target
        append ijk where we find target
        then we check if anything infront of j is a dupe and shift there to start again
        '''
        res = []
        nums.sort()

        for i in range(len(nums)):
            if nums[i] > 0: #cant get to 0
                break
            if i > 0 and nums[i-1] == nums[i]: #dupe
                continue

            j = i+1
            k = len(nums)-1
            while j < k: 
                total = nums[i] + nums[j] + nums[k]
                if total > 0:
                    k-=1
                elif total < 0:
                    j+=1
                else:
                    res.append([nums[i],nums[j],nums[k]])
                    k-=1
                    j+=1
                    while j < k and nums[j] == nums[j-1]:
                        j+=1
        return res

