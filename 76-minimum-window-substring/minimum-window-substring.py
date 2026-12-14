'''
    A D O B E C O D E B A N C
                            r
                       l
'''

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # have, need
        need = Counter(t)
        window = collections.defaultdict(int)
        have = 0
        minSize = float('inf')
        minL, minR = -1, -1

        l = 0
        for r, c in enumerate(s):
            window[c] += 1

            if window[c] == need[c]:
                have += 1

            # shrink the window once haves == need
            while have == len(need):
                if r - l + 1 < minSize:
                    minSize = r - l + 1
                    minL, minR = l, r
                
                window[s[l]] -= 1
                if window[s[l]] < need[s[l]]:
                    have -= 1
                l += 1

        return "" if minSize == float('inf') else s[minL:minR + 1]