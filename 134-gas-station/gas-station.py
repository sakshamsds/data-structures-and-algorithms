'''
    1   2   3   4   5
    3   4   5   1   2
   -2  -2  -2   3   3
'''

class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(cost) > sum(gas):
            return -1

        start, curTank = 0, 0
        for i in range(len(gas)):
            curTank += gas[i] - cost[i]
            if curTank < 0:
                start = i + 1
                curTank = 0

        return start