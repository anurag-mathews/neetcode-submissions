# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, limit):
        if self.preOrderIndex >= len(preorder):
            return None
        if inorder[self.inOrderIndex] == limit:
            self.inOrderIndex += 1
            return None
        root = TreeNode(preorder[self.preOrderIndex])
        self.preOrderIndex += 1
        root.left = self.dfs(root.val)
        root.right = self.dfs(limit)
        return root
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.preOrderIndex = 0
        self.inOrderIndex = 0
        return self.dfs(float('inf'))
    