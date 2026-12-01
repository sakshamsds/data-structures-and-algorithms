'''
            1   2   3   4   5   6   7   8   9   10
    5                       3   3   3   3   3   3
    4                   1   3   3   3   3   4   4


dp[r][c] = max(dp[r - 1][c], dp[r][c - buy] + sell - buy)
'''

class Solution:
    def maximumProfit(self, present: list[int], future: list[int], budget: int) -> int:
        dp = [0] * (budget + 1)
        for buy, sell in zip(present, future):
            newDp = dp[:]
            profit = sell - buy
            for curBudget in range(budget + 1):
                if curBudget < buy or profit <= 0:
                    continue
                newDp[curBudget] = max(
                    dp[curBudget],       # don't buy current
                    dp[curBudget - buy] + profit     # buy current
                )
            dp = newDp
        return dp[-1]