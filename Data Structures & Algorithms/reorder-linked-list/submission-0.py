import math
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def printNodes(self, head: Optional[ListNode]):
        text = ""
        curr = head
        while curr:
            text += "--> " + str(curr.val)
            curr = curr.next
        print(text)

    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1) traverse linked list for length. O(n)
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1
        # print(length)

        # 2) split lists in half. O(1)
        half = math.ceil(length / 2)
        tail = head
        prev = None
        for i in range(half):
            prev = tail
            tail = tail.next
        prev.next = None
            
        # print(tail.val)

        # 3) reverse second list. O(n)
        prev = None
        while tail:
            # print(tail.val)
            temp = tail.next
            tail.next = prev
            prev = tail
            tail = temp
        # 4) zipper merge the lists. O(n)
        head1 = head
        head2 = prev
        # self.printNodes(head1)
        # self.printNodes(head2)
        # print("zip: ", head1.val, head2.val)
        while head1 and head2:
            print(head1.val, head2.val)
            temp = head1.next
            head1.next = head2
            head1 = temp

            temp = head2.next
            head2.next = head1
            head2 = temp
        
