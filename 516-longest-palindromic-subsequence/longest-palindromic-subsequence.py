class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        
        def lcs(s1, s2):
            rows, cols = len(s1), len(s2)
            dp = [0] * (cols + 1)

            for r in range(rows):
                newDp = [0] * (cols + 1)
                for c in range(1, cols + 1):
                    increment = 1 if s1[r] == s2[c - 1] else 0
                    if s1[r] == s2[c - 1]:
                        newDp[c] = dp[c - 1] + 1
                    else:
                        newDp[c] = max(dp[c], newDp[c - 1])
                # print(dp)
                dp = newDp
            return dp[-1]

        return lcs(s, s[::-1])