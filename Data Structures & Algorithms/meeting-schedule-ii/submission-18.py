"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int: 
        #sort by start, we want to keep all overlapping intervals in heap bc len of heap will be amount of days we need
        #go through intervals, if we find nonoverlapping interval we replace it
        #we can just store end of each interval in heap
        intervals.sort(key = lambda i :i.start)
        minHeap = []
        for interval in intervals:
            if minHeap and minHeap[0] <= interval.start:
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, interval.end)

        return len(minHeap)

