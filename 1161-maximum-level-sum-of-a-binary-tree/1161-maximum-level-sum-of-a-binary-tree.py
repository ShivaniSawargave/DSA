# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def maxLevelSum(self, root):
        queue = deque([root])

        max_sum = float('-inf')
        answer = 1
        level = 0

        while queue:
            level += 1
            n = len(queue)
            total = 0

            for i in range(n):
                node = queue.popleft()
                total += node.val

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            if total > max_sum:
                max_sum = total
                answer = level

        return answer  