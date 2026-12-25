# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def printNodes(self, head):
        text = ""
        while head:
            text += "--> " + str(head.val)
            head = head.next
        print(text)
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # 1) create dummy node, revHead ptr, 
        dummy = ListNode()
        revHead = dummy
        # 2) tail = 1st node, reverse until k nodes reversed
        tail = head
        curr = head
        prev = None
        steps = 0
        while True:
            if steps < k and curr:
                # print(curr.val)
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
                steps += 1
            # 4) re-reverse any remainder not meeting k, set revHead.next = 1st node
            elif steps < k:
                revHead.next = tail
                tail.next = None
                # print(curr, revHead.val, tail.val, prev.val, prev.next.val)
                # self.printNodes(dummy.next)
                # self.printNodes(prev)
                curr = prev
                prev = None
                while curr:
                    temp = curr.next
                    curr.next = prev
                    prev = curr
                    curr = temp

                break

            # 3) revHead.next = kth node, revHead = tail
            else:
                revHead.next = prev
                # print(revHead.val, revHead.next.val if revHead.next else None, tail.val, tail.next.val if tail.next else None)
                revHead = tail

                if not curr:
                    tail.next = None
                    # print(curr.val)
                    break
                tail = curr
                steps = 0
        
        return dummy.next
