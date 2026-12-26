# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        q = deque([root])
        ret = []
        curr = None

        while True:
            levelLen = len(q)
            if levelLen == 0:
                break
            for i in range(levelLen):
                curr = q.popleft()
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            ret.append(curr.val)
            # print(curr.val)
        
        # print(ret)
        return ret


