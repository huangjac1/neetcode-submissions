# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        '''
        l = 4 
        x = 2 
        '''
        dummy = ListNode(0,head)

        length = 0 
        cur = head
        while cur:
            length+=1
            cur = cur.next
        x = length - n
        if x == 0:
            return head.next
        cur = head
        print(x)
        for i in range(x):
            if (i+1) == x:
                print(i+1)
                cur.next = cur.next.next
            cur = cur.next

        return dummy.next