# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        oneStep = head
        twoStep = head

        while oneStep and twoStep and twoStep.next:
            oneStep = oneStep.next
            twoStep = twoStep.next.next
            # print(oneStep.val, twoStep.val if twoStep else None)

            if oneStep and twoStep and oneStep == twoStep:
                return True


        return False