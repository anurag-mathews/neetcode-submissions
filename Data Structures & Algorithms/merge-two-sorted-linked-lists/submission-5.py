# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def printList(self, head):
        curr = head
        values = []

        while curr:
            values.append(str(curr.val))
            curr = curr.next

        print(" -> ".join(values))
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None

        if not list1:
            return list2
        if not list2:
            return list1

        curr1 = list1
        curr2 = list2
        head = None
        if curr1.val <= curr2.val:
            head = curr1
        else:
            head = curr2
        temp = None
        print(head.val)
        while curr1 and curr2:
            print(curr1.val, curr2.val)
            if curr1.val <= curr2.val:
                if curr1.next and curr1.next.val <= curr2.val:
                    curr1 = curr1.next
                else:
                    temp = curr1.next
                    curr1.next = curr2
                    curr1 = temp
            else:
                if curr2.next and curr2.next.val < curr1.val:
                    curr2 = curr2.next
                else:
                    temp = curr2.next
                    curr2.next = curr1
                    curr2 = temp
        

        print(curr1.val if curr1 else None, curr2.val if curr2 else None)
        self.printList(head)

        return head