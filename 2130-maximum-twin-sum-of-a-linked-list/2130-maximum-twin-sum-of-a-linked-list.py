# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        arr = []

        curr = head
        while curr:
            arr.append(curr.val)
            curr = curr.next

        start = 0
        end = len(arr) - 1
        max_sum = 0

        while start < end:
            total = arr[start] + arr[end]
            max_sum = max(max_sum, total)

            start += 1
            end -= 1

        return max_sum
        