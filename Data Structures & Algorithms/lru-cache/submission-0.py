class Node:
    def __init__(self, key, value, nxt=None, prev=None):
        self.key = key
        self.value = value
        self.nxt = nxt
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} #key -> node ptr
        self.startNode, self.endNode = Node(0, 0), Node(0, 0)
        self.startNode.nxt = self.endNode
        self.endNode.prev = self.startNode

    def insert(self, node: Node): #at left
        node.nxt, node.prev = self.startNode.nxt, self.startNode
        self.startNode.nxt.prev = node
        self.startNode.nxt = node
        
    def remove(self, node: Node):
        node.prev.nxt, node.nxt.prev = node.nxt, node.prev

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        self.remove(self.cache[key])
        self.insert(self.cache[key])
        return self.cache[key].value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
        if len(self.cache) > self.cap:
            del self.cache[self.endNode.prev.key]
            self.remove(self.endNode.prev)

        
