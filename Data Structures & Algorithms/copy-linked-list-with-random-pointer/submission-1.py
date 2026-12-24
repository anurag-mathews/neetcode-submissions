"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def printNode(self, head):
        text = ""
        while head:
            text += "--> " + str(head.val)
            head = head.next
        print(text)

    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # 1) first pass - hard copy w/ self.next while randDict = {curr.random: me}
        randDict = {}
        curr = head
        dummy = Node(x=-1)
        prev = dummy
        while curr:
            # print(curr.val)
            newNode = Node(x=curr.val)
            prev.next = newNode
            prev = newNode
            if curr.random:
                # print("RANDOM: ", curr.val, curr.random)
                if curr.random not in randDict:
                    randDict[curr.random] = []
                randDict[curr.random].append(newNode)
            curr = curr.next
        # print(randDict)
        # self.printNode(dummy.next)

        # 2) second pass - at random, check ranDict. If present, me.random = random
        curr = head
        currNew = dummy.next

        while curr and currNew:
            if curr in randDict:
                for node in randDict[curr]:
                    node.random = currNew
            # print(curr.random.val if curr.random else None, currNew.random.val if currNew.random else None)
            curr = curr.next
            currNew = currNew.next


        return dummy.next