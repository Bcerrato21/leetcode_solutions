#problem 19 remove nth node from end of list 


from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode(None, head)
        prev = dummy

        fastcounter = head
        slowcounter = head

        for _ in range(n):
            fastcounter = fastcounter.next

        while fastcounter != None:
            prev = slowcounter
            fastcounter = fastcounter.next
            slowcounter = slowcounter.next

        prev.next = prev.next.next
        

        return dummy.next
        

# The reason .next.next wasnt working for me was because it was out of range duhhhh
'''
Slightly better solution I found
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(-1, head)
        slow = fast = dummy
        # -1 -> 1 -> 2 -> 3 -> 4 -> 5
        count = 0
        while fast:
            fast = fast.next
            if count > n:
                slow = slow.next
            count += 1
        if slow and slow.next:
            slow.next = slow.next.next
        return dummy.next
'''