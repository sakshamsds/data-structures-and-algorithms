class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        # remove the most frequent elements
        freqs = [(-freq, num) for num, freq in collections.Counter(arr).items()]
        heapq.heapify(freqs)
        size = len(arr)
        removals = 0
        while size > len(arr) // 2:
            freq, _ = heapq.heappop(freqs)
            freq = -freq
            size -= freq
            removals += 1
        return removals