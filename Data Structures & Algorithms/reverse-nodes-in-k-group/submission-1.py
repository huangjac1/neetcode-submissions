# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def getKth(cur,k):
            while cur and k:
                cur = cur.next
                k-=1
            return cur
        
        dummy = ListNode(0,head)
        prevGroup = dummy

        while True:
            kth = getKth(prevGroup,k)
            if not kth:
                break
            
            nextGroup = kth.next

            curr,prev = prevGroup.next, kth.next
            while curr != nextGroup:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            
            temp = prevGroup.next
            prevGroup.next = kth
            prevGroup = temp
        
        return dummy.next