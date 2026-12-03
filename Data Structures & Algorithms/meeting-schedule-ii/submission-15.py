"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        '''
        we need to sort input
        store ends of all overlapping intervals
        if we ever find a non overlapping interval we pop
        and replace with new end
        if we ever find nonoverlapping we have to keep the interval whose end is the latest
        '''
        intervals.sort(key=lambda i: i.start)
        minhp = []
        for interval in intervals:
            if minhp and minhp[0] <= interval.start: #Nooverlap
                heapq.heappop(minhp)
            heapq.heappush(minhp,interval.end)
        return len(minhp) #each remaining interval reprents a new day and the latest time of each day




