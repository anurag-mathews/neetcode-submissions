# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        q = deque([root])
        qNext = deque()
        levels = []
        level = []

        while True:
            while len(q) > 0:
                node = q.popleft()
                level.append(node.val)
                # print(node.val)
                if node.left:
                    qNext.append(node.left)
                    # print(node.left.val)
                if node.right:
                    qNext.append(node.right)
                    # print(node.right.val)
            q = qNext
            qNext = deque()
            levels.append(level)
            # print(level)
            level = []
            if len(q) == 0:
                break
        # print(levels)
        return levels