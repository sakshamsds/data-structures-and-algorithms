class Solution:
    def bulbSwitch(self, n: int) -> int:
        # perfect squares have odd num of factors
        # non perfect squares have non-perfect squares have an even number of factors

        # find number of perfect squares <= n
        return int(math.sqrt(n))