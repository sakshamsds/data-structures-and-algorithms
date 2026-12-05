class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        numChildren += 1

        # simulate
        t = 0
        while numChildren > 0:
            candies = 12
            if numAdults >= 4:
                numAdults -= 4
                candies -= 4
            else:
                candies -= numAdults
                numAdults = 0

            numChildren -= candies
            if numChildren <= 0:
                return t
            t += 5

        return -1