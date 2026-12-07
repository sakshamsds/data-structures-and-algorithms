class Solution:
    def minimumBuckets(self, s: str) -> int:
        N = len(s)

        buckets = 0
        lastBucketIdx = -2
        i = 0
        while i < N:
            if s[i] == '.' or lastBucketIdx == i - 1:
                i += 1
                continue

            rightBlocked = i + 1 == N or s[i + 1] == 'H'
            leftBlocked = i == 0 or s[i - 1] == 'H'
            
            if rightBlocked and leftBlocked:
                return -1
            
            if rightBlocked:        # place left
                lastBucketIdx = i - 1
            else:
                # greedily place right
                lastBucketIdx = i + 1
            buckets += 1
            i += 1
        
        return buckets