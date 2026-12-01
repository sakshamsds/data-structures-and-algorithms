class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freqs = collections.Counter(nums)
        return heapq.nlargest(k, freqs, key=lambda x:freqs[x])