# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return None

        curr = head
        l = 0

        # Count nodes
        while curr is not None:
            curr = curr.next
            l += 1

        curr = head

        # Move to the node before the middle
        for i in range((l // 2) - 1):
            curr = curr.next

        # Delete middle node
        curr.next = curr.next.next

        return head
