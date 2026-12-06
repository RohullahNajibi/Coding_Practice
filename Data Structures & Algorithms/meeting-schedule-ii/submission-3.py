"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # [5, 10], [6, 9]
        # [5, 6] [10, 9]
        # [5, 6] [10, 9]
        start = []
        end = []

        for interval in intervals:
            start.append(interval.start)
            end.append(interval.end)
        start.sort()
        end.sort()

        s = 0
        e = 0
        result = 0
        count = 0

        while s < len(start):
            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                count -= 1
                e += 1
            result = max(result, count)
        return result
            