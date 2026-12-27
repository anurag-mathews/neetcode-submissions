# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def dfs(self, root: TreeNode, maxValue: int):
        if root.val >= maxValue:
            self.goodNodes += 1
        if root.left:
            self.dfs(root.left, max(maxValue, root.val))
        if root.right:
            self.dfs(root.right, max(maxValue, root.val))
    def goodNodes(self, root: TreeNode) -> int:
        # 1) self.goodNodes = 0
        # 2) helper function dfs(self, root, maxValue). Updates goodNodes.
        # 3) return self.goodNodes
        self.goodNodes = 0
        self.dfs(root, (-1 * math.inf))
        return self.goodNodes