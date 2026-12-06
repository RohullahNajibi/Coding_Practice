class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # [1, 3] [1, 5]
        intervals = sorted(intervals)

        merge = [intervals[0]]

        for i in range(1, len(intervals)):
            next = intervals[i]

            last = merge[-1]

            if next[0] <= last[1]:
                last[1] = max(next[1], last[1])
            else:
                merge.append(next)
        return merge