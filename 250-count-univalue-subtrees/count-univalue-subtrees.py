# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countUnivalSubtrees(self, root: TreeNode | None) -> int:
        count = 0

        def dfs(node):      # validSubtree, val
            nonlocal count
            if not node:
                return True, inf

            leftSame, leftVal = dfs(node.left)
            rightSame, rightVal = dfs(node.right)

            if leftVal == inf and rightVal == inf:  # leaf node
                count += 1
                return True, node.val

            if leftVal == inf:
                if rightSame and rightVal == node.val:
                    count += 1
                    return True, node.val
                return False, node.val

            if rightVal == inf:
                if leftSame and leftVal == node.val:
                    count += 1
                    return True, node.val
                return False, node.val

            if leftSame and rightSame and leftVal == rightVal and leftVal == node.val:
                count += 1
                return True, node.val

            return False, node.val

        dfs(root)
        return count