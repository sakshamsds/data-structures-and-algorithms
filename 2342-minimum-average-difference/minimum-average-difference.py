class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # prefix average as we go right
        # suffix average, pre calculate
        minAvgDiff, minAvgDiffIdx = float('inf'), 0

        N = len(nums)
        prefixSum, suffixSum = 0, sum(nums)

        for i in range(N):
            prefixSum += nums[i]
            suffixSum -= nums[i]
            if i < N - 1:
                curAvgDiff = abs(prefixSum // (i + 1) - suffixSum // (N - i - 1))    
            else:
                curAvgDiff = prefixSum // N
            # print(prefixSum, suffixSum, curAvgDiff)
            if curAvgDiff < minAvgDiff:
                minAvgDiff, minAvgDiffIdx = curAvgDiff, i

        return minAvgDiffIdx
        