"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = []
        end = []

        for interval in intervals:
            start.append(interval.start)
            end.append(interval.end)
    
        start.sort()
        end.sort()

        s = 0
        e = 0
        count = 0
        result = 0

        # [2, 3], [4, 5]
        # [2, 4] [3, 5]

        while s < len(start):
            if start[s] < end[e]:
                count += 1
                s += 1
            else:
                e += 1
                count -= 1
            result = max(count, result)
        return result

