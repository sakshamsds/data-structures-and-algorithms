class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        return math.ceil(len(nums) / 2)