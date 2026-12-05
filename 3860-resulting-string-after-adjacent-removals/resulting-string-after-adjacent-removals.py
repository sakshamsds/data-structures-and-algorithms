class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        nbrs = {}
        nbrs['a'] = ['b', 'z']
        nbrs['z'] = ['a', 'y']

        for c in s:
            if c not in nbrs:
                nbrs[c] = [chr(ord(c) - 1), chr(ord(c) + 1)]
            if stack and stack[-1] in nbrs[c]:
                stack.pop()
            else:
                stack.append(c)

        # print(nbrs)
        return ''.join(stack)