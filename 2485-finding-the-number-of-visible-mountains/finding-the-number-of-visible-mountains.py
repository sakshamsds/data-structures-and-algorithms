class Solution:
    def visibleMountains(self, peaks: list[list[int]]) -> int:
        intervals = [(x - y, x + y) for x, y in peaks]
        intervals.sort(key=lambda x: (x[0], -x[1]))

        # merge intervals
        count = 0
        prevEnd = -float('inf')
        # print(intervals)
        for i, (start, end) in enumerate(intervals):
            if prevEnd < end:
                prevEnd = end
                if i == len(peaks) - 1 or intervals[i] != intervals[i + 1]:
                    count += 1
        return count 
