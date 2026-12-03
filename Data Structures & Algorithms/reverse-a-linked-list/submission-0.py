# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 0 1 2 3 
        # 0  
        prev,curr = None, head 
        if not head:
            return None

        while curr:
            temp = curr.next 
            curr.next = prev # we want to flip where head points going from right to left
            prev = curr
            curr = temp

        return prev