class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # [2, 5], [3, 10]
        intervals.sort()

        results = [intervals[0]]

        for i in range(1, len(intervals)):
            next = intervals[i]
            last = results[-1]

            if next[0] <= last[1]:
                last[1] = max(last[1], next[1])
            else:
                results.append(next)
        return results

