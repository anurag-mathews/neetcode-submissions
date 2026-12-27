# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def dfs(self, root: Optional[TreeNode]):
        if not root:
            return True, 0, 0
        if root.left:
            if root.left.val >= root.val:
                return False, 0, 0
        if root.right:
            if root.right.val <= root.val:
                return False, 0, 0
        small = big = root.val
        if root.left:
            valid, minimum, maximum = self.dfs(root.left)
            if not valid or maximum >= root.val:
                return False, 0, 0
            small = minimum
        if root.right:
            valid, minimum, maximum = self.dfs(root.right)
            if not valid or minimum <= root.val:
                return False, 0, 0
            big = maximum
        return (True, small, big)
        
        
        
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # 1) res = True
        # 2) helper func dfs(self, root) -> (bool, min, max)
        # 3) if left max > root or right min < root, return false up chain
        # 4) return res
        return self.dfs(root)[0]