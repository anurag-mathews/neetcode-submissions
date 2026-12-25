# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        stack1 = [p]
        stack2 = [q]

        while stack1 and stack2:
            node1, node2 = stack1.pop(), stack2.pop()
            if node1 == None and node2 == None:
                continue
            if not node1 or not node2 or node1.val != node2.val:
                return False
            
            stack1.extend([node1.right, node1.left])
            stack2.extend([node2.right, node2.left])


        if stack1 or stack2:
            return False
        return True

