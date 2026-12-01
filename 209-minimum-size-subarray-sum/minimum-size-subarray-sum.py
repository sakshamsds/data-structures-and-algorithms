class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l = 0
        minSize = float('inf')
        windowSum = 0
        for r in range(len(nums)):
            windowSum += nums[r]
            while windowSum >= target:
                minSize = min(minSize, r - l + 1)
                windowSum -= nums[l]
                l += 1
        return minSize if minSize != float('inf') else 0