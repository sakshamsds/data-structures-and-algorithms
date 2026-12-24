class Solution:
    def uniqueLetterString(self, s: str) -> int:
        lastSeen = [(-1, -1) for _ in range(26)]        # prevSeen, prevPrevSeen
        idxTotal = 0
        contribution = 0

        for i, c in enumerate(s):
            idx = ord(c) - ord('A')
            prevPrevSeen, prevSeen = lastSeen[idx]
            idxTotal += (i - prevSeen) + (prevPrevSeen - prevSeen)
            contribution += idxTotal
            lastSeen[idx] = (prevSeen, i)


        return contribution