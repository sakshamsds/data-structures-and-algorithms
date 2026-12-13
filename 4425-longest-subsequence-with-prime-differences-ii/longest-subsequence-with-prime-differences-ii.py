'''
    diff is prime number

    1   4   6   10
    1   2   3   1
'''


class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        # pre compute primes
        MAX = max(nums) - min(nums) + 1
        primes = [0, 0] + [1] * MAX

        div = 2
        while div * div <= MAX:
            if primes[div] == 1:
                for num in range(div * div, MAX, div):
                    primes[num] = 0
            div += 1

        primes = set([i for i, num in enumerate(primes) if num == 1])
        # print(primes)

        N = len(nums)
        dp = [1] * N
        for i in range(1, N):
            for j in range(i):            
                left, right = nums[j], nums[i]
                if abs(nums[i] - nums[j]) in primes:
                    dp[i] = max(dp[i], 1 + dp[j])

        return max(dp)
