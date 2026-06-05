# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = ListNode(0)
        dummy.next = head

        #Compute Length
        length = 0
        current = head
        while current!= None:
            length+=1
            current = current.next
        
        # 2. Find node before the one to remove
        target = length - n
        
        current = dummy
        for _ in range(target):
            current = current.next

        # 3. Remove node
        current.next = current.next.next

        return dummy.next




        