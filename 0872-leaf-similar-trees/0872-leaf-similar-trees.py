# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1, root2):

        def get_leaves(root):
            if root is None:
                return []

            # Check if it is a leaf node
            if root.left is None and root.right is None:
                return [root.val]

            left = get_leaves(root.left)
            right = get_leaves(root.right)

            return left + right

        return get_leaves(root1) == get_leaves(root2)      