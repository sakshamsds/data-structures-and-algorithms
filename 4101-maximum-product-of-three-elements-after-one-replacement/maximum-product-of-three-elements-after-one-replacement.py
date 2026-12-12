class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = 0

        for num in nums:
            num_abs = abs(num)
            if num_abs > max1:
                max1, max2 = num_abs, max1
            elif num_abs > max2:
                max2 = num_abs

        return max1 * max2 * 10**5