"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda i:i.start) # sort meetings by start
        minHeap = []
        
        for interval in intervals:
            if minHeap and minHeap[0] <= interval.start:
                '''
                #if the end of the meeting is less than the start then that means those two
                have no conflicts so we pop the earlier one and push the later meeting
                ''' 
                heapq.heappop(minHeap)
            heapq.heappush(minHeap,interval.end)
            print(minHeap)
        return len(minHeap) # we return number of meetings that do have conflicts with each other
