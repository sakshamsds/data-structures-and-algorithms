class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        # we are only looking at the right
        N = len(heights)
        stack = []      # look towards right
        res = [0] * N
        for i in range(N - 1, -1, -1):
            pops = 0
            while stack and stack[-1] <= heights[i]:
                stack.pop()
                pops += 1
            res[i] = pops + 1 if stack else pops
            stack.append(heights[i])
        return res