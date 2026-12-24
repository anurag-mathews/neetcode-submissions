# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # 1) dummy, prev, curr1, curr2, carry
        dummy = ListNode()
        prev = dummy
        curr1 = l1
        curr2 = l2
        carry = 0

        # 2) iterate simultaneously until both none's & create newNode, update carry
        while curr1 or curr2:
            col = carry + (curr1.val if curr1 else 0) + (curr2.val if curr2 else 0)
            carry = col // 10
            digit = col % 10

            newNode = ListNode(val=digit)
            prev.next = newNode
            prev = newNode

            curr1 = curr1.next if curr1 and curr1.next else None
            curr2 = curr2.next if curr2 and curr2.next else None

        # 3) one last carry check
        if carry > 0:
            newNode = ListNode(val=carry)
            prev.next = newNode


        return dummy.next