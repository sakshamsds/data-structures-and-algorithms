# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''         1
stack, 4    2-3 
'''

class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        stack = []
        # resolve based on the closing bracket

        def extractNum(j):
            neg, num = False, []
            if s[j] == '-':
                neg, j = True, j + 1
            while j < len(s) and s[j].isdigit():
                num.append(s[j])
                j += 1
            num = int(''.join(num))
            return -num if neg else num, j

        i = 0
        while i < len(s):
            # print(stack)
            if s[i] == '(':
                i += 1
            elif s[i] == ')':       # resolve
                child = stack.pop()
                parent = stack[-1]
                if not parent.left:
                    parent.left = child
                else:
                    parent.right = child
                i += 1
            else:   # number, can start with a negative
                num, j = extractNum(i)
                stack.append(TreeNode(num))
                i = j

        return stack[0] if stack else None