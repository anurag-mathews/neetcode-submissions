# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root: Optional[TreeNode], k: int):
        if not root:
            return k, -1

        if root.left:
            k, value = self.dfs(root.left, k)
            if k == 0:
                return 0, value
        k -= 1
        if k <= 0:
            return 0, root.val
        return self.dfs(root.right, k)
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        return self.dfs(root, k)[1]
        # 1) res = helper dfs(self, root, k) -> k, value
        # 2) if k == 0, return value
        # 3) if root.left dfs() root.left. Else k - 1 current node and return dfs(root.right)
        # 4) return res