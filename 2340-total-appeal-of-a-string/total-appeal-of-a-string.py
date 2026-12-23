class Solution:
    def appealSum(self, s: str) -> int:
        # check contribution of each character to prefix strings ending at i
        lastSeen = [-1] * 26
        total = 0
        contributions = []

        for i, c in enumerate(s):
            idx = ord(c) - ord('a')
            total += i - lastSeen[idx]  # number of contributions at current idx char
            contributions.append(total)
            lastSeen[idx] = i
        
        # print(contributions)
        return sum(contributions)

        