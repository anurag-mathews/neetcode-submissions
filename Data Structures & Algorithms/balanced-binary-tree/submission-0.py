# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def getDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        lDepth = self.getDepth(root.left)
        rDepth = self.getDepth(root.right)
        if math.fabs(lDepth - rDepth) > 1:
            self.balanced = False
        return 1 + max(lDepth, rDepth)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # 1) self.balanced = True
        self.balanced = True
        # 2) getDepth helper function. self.balanced = False if depths differ > 1.
        # 2) returns depth.
        self.getDepth(root)
        # 3) return self.balanced
        return self.balanced