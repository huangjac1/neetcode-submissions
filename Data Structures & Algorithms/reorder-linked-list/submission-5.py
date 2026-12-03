# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head,head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        cur = slow.next
        prev = None

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        slow.next = None
        while prev:
            tmp1 = head.next
            tmp2 = prev.next
            head.next = prev
            prev.next = tmp1

            head = tmp1
            prev = tmp2