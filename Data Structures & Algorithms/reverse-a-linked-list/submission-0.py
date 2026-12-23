# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        prev = head
        # print(prev.val)
        curr = head.next
        # print(curr.val)

        while curr.next:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode
            # print(curr.val)

        curr.next = prev
        head.next = None

        return curr
