# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 1) get list length
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        # print(length)

        # 2) index = len(list) - n
        index = length - n
        # print(index)
        # 3) delete index i.e. node index + 1
        curr = head
        dummy = ListNode(next=head)
        prev = dummy
        for i in range(index + 1):
            if i == index:
                prev.next = curr.next
            else:
                prev = curr
                curr = curr.next


        return dummy.next