"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        oldToNew = {}

        def dfs(old):
            new = Node(old.val)
            oldToNew[old] = new

            for oldN in old.neighbors:
                if oldN in oldToNew:
                    new.neighbors.append(oldToNew[oldN])
                else:
                    new.neighbors.append(dfs(oldN))

            return new

        

        return dfs(node)