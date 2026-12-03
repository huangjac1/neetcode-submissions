# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = head 
        length = 0
        cur = head
        while cur:
            length+=1
            cur = cur.next
        x = length - n
        if x == 0:
            return head.next 
        cur = head
        for i in range(length-1):
            if i + 1 == x:
                cur.next = cur.next.next
                break
            cur = cur.next

        return head