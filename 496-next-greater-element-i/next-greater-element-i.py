class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        store = {}      # num -> next greater
        for num in nums2[::-1]:
            while stack and stack[-1] < num:
                stack.pop()
            store[num] = -1 if not stack else stack[-1]
            stack.append(num)

        return [store[num] for num in nums1]