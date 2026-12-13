'''
            0   1   2   3
            4   5   5   4
    l       r   
        l       r
            l       r
                l       r

            4   4       4   4

            
            3   3   3   3
            l   r               1
                l   r           2
                    l   r       3

    TC - O(n**2)
    SC - O(1)

    freqs (sum, count) will lag by d
    two pointers
'''

class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def digitSum(num):
            return sum(map(int, list(str(num))))

        freqs = collections.defaultdict(int)      # sum, count
        pairs = l = 0
        for r in range(d, len(nums)):
            lSum, rSum = digitSum(nums[l]), digitSum(nums[r])
            freqs[lSum] += 1
            pairs += freqs[rSum]
            l += 1

        return pairs