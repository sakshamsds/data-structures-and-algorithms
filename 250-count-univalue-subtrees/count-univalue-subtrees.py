# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countUnivalSubtrees(self, root: TreeNode | None) -> int:
        count = 0

        def dfs(node):  # is valid
            nonlocal count
            if not node:
                return True

            leftValid = dfs(node.left)
            rightValid = dfs(node.right)

            if leftValid and rightValid:
                if node.left and node.left.val != node.val:
                    return False
                if node.right and node.right.val != node.val:
                    return False
                count += 1
                return True
            return False

        dfs(root)
        return count