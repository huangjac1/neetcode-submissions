class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        found = set()

        for triple in triplets:
            if triple[0] > target[0] or triple[1] > target[1] or triple[2] > target[2]:
                continue
            
            for i,v in enumerate(triple):
                if v == target[i]:
                    found.add(i)
        
        return len(found) == 3