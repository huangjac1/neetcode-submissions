# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # find length of LL
        length = 0
        cur = head
        while cur:
            cur = cur.next
            length+=1
        #nth node is length - n from the head
        length -= n
        #dummy that points to head
        dummy = ListNode(0,head)
        cur = dummy
        while length:
            cur = cur.next
            length-=1
        cur.next = cur.next.next if cur.next.next else None

        return dummy.next

        
            