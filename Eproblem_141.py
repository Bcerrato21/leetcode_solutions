# Problem 141 Linked List Cycle 
# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        while head != None: # check if we have reached the end of the linked list
            if head in seen: # check if we have seen the same node twice (in ll repeating vals not allowed) (O(1) search time sets)
                return True # Return true if we have seen the same val twice, this means theres a cycle
            seen.add(head) # add this current head value to te set "seen"
            head = head.next # iterate through the ll
        return False # if we have broken the loop, there is no cycle and we return False

    def hasCycle2(self, head: Optional[ListNode]) -> bool:
        fast = head.next.next
        slow = head

        while fast != None and slow != None:
            fast = head.next.next
            slow = head
            if fast == slow:
                return True
        return False


sol = Solution()
sol.hasCycle([1])
sol.hasCycle([1,2])
sol.hasCycle([3,2,0,-4])
sol.hasCycle([])
