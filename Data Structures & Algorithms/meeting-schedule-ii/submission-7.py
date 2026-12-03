"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda i:i.start)
        h = []
        for i in range(len(intervals)):
            if h and intervals[i].start >= h[0]:
                heapq.heappop(h)
            heapq.heappush(h,intervals[i].end)
        print(h)
        return len(h) 
        