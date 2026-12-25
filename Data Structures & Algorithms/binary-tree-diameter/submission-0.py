# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def getDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        lDepth = self.getDepth(root.left)
        rDepth = self.getDepth(root.right)
        diameter = lDepth + rDepth
        self.maxDepth = max(self.maxDepth, diameter)
        return 1 + max(lDepth, rDepth)
        
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.maxDepth = 0
        self.getDepth(root)
        return self.maxDepth
