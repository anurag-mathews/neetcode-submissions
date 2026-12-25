# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isEqualTree(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        while root1 and root2:
            if root1.val != root2.val:
                return False
            return self.isEqualTree(root1.left, root2.left) and self.isEqualTree(root1.right, root2.right)

        if root1 or root2:
            return False
        return True

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if self.isEqualTree(root, subRoot):
            return True

        if not root:
            return False
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)