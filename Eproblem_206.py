# Problem 206 reverse linked list 
# works, took like 3 hours plus to actually underatand

from typing import Optional

class ListNode: # Definition for singly-linked list.
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
    
        node = None # the "point to next" node

        while head:
            temp = head.next # save 2 -> 3
            head.next = node # make 1 -> 2 into 1 -> None
            node = head # make the next pointer to be curr ll
            head = temp # iterate to the next ll
            
            
            
        
        return node

            
            
        
        #print (head.val,head.next)
        #head = head.next
        #(head.val,head.next)
        return reverse
    @staticmethod
    def CreateLL(lst):
        head = None
        for val in reversed(lst):
            head = ListNode(val,head)
        return head

sol = Solution()
testll1 = sol.CreateLL(lst = [1,2,3,4,5])
print(sol.reverseList(testll1))
