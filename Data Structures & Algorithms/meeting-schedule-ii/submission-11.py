"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda i: i.start)
        hp = []
        for interval in intervals:
            if hp and hp[0] <= interval.start:
                old = heapq.heappop(hp)
                heapq.heappush(hp,max(interval.end,old))
            else:
                heapq.heappush(hp,interval.end)

        return len(hp)
        