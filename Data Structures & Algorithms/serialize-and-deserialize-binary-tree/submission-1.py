# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        q = deque([root])
        while q:
            node = q.popleft()
            if node:
                res.append(str(node.val))
                q.extend([node.left, node.right])
            else:
                res.append("N")
        res = ",".join(res)
        # print(res)
        return res
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        print(data)
        if not data or data[0] == "N":
            return None
        head = TreeNode(int(data[0]))
        q = deque([head])
        i = 1
        while q:
            node = q.popleft()
            if data[i] != "N":
                node.left = TreeNode(int(data[i]))
                q.append(node.left)
            i += 1
            if data[i] != "N":
                node.right = TreeNode(int(data[i]))
                q.append(node.right)
            i += 1

        return head
