class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freqs = collections.Counter(words)
        return heapq.nsmallest(k, freqs, key=lambda x: (-freqs[x], x))
