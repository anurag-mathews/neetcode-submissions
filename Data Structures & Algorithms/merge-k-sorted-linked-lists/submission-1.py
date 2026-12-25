# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math
import heapq
class Solution: 
    def printNodes(self, head):
        text = ""
        while head:
            text += "--> " + str(head.val)
            head = head.next
        print(text)

    # def getMinNode(self, lists: List[Optional[ListNode]]) -> int:
    #     minimum = math.inf
    #     minIndex = -1

    #     for i, li in enumerate(lists):
    #         if li and li.val < minimum:
    #             minimum = li.val
    #             minIndex = i
    #     # print(minIndex, minimum)
    #     return minIndex


    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        h = []
        # Heapify first. #O(k)
        for i, li in enumerate(lists):
            if li:
                heapq.heappush(h, (li.val, i))

        # print(h)
        
        while True:
            if len(h) == 0:
                break
            _, minIndex = heapq.heappop(h) #index
            minNode = lists[minIndex]
            curr.next = minNode
            curr = minNode
            lists[minIndex] = lists[minIndex].next
            if lists[minIndex]:
                heapq.heappush(h, (lists[minIndex].val, minIndex))

        # self.printNodes(dummy.next)

        return dummy.next