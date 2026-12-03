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
        while cur: #find total length of linked list
            length+=1
            cur = cur.next

        x = length - n #find how many moves we needa do to get to before node we wanna remove
        if x == 0: #if x == 0 its n == length so we just remove the one and return a None
            return head.next 
        
        cur = head
        for i in range(length-1): #go through linked list
            if i + 1 == x: #if the next value is the one we wanna remove 
                cur.next = cur.next.next #we remove it
                break
            cur = cur.next #go to next node

        return head