'''
    nums -> idx
    put new key, remove old key
    2   1
    3   0
    7   2
    1   3

    make result array
    
    TC - O(N + M) 
    SC - O(N)
'''

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idxMap = {num: i for i, num in enumerate(nums)}

        # iterate over operations
        for prev, new in operations:
            idxMap[new] = idxMap[prev]
            idxMap.pop(prev)

        res = [0] * len(nums)
        for num, idx in idxMap.items():
            res[idx] = num

        return res