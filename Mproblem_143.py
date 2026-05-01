#Problem 143 reorder list lls 
#NEEDED ALOT OF HELP FOR THIS ONE, GOOD TO REVISIT:
'''
uses techniques: reverse ll, fast & slow pointers in ll, and alternate 2 ll
'''

from typing import Optional

# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next




# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        dummy = head
 
        fast = head # iterate fast
        slow = head # iterate 1/2 speed of fast

        # find the halfway point of the ll
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # split the first and second half of the list so 1st >= 2nd
        secondhead = slow.next
        slow.next = None

        # reverse 2nd ll
        temp = None

        while secondhead:
            save = secondhead.next
            secondhead.next = temp
            temp = secondhead
            secondhead = save

        secondhead = temp  # restore reversed list head

        first = head
        second = secondhead

        while second:
            tmp1 = first.next
            tmp2 = second.next

            first.next = second
            second.next = tmp1

            first = tmp1
            second = tmp2


            
            




