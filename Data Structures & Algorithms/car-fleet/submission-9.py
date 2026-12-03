class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        we have to sort by positions reversed
        this is because the car in the front is the bottle neck for cars behind
        utilize stack to track number of car fleets
        if we find a car that should finish at the same time or earlier than the 
        previous then we combine fleets and pop the newest one.
        8 6
        1 2
        '''
        pairs = [(p,s) for p,s in zip(position,speed)] 
        pairs.sort(reverse=True)
        first = float('-inf')
        count = 0
        for p,s in pairs:
            #calculate time each pair (car) reaches the end.
            finish = (target-p)/s
            if first >= finish:
                count+=1
            else:
                first = finish

        return len(position) - count