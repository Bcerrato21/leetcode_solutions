# Problem 21 Merge Two Sorted Lists 


# This would work if we were using lists: we are given list node though

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        mylist = ListNode()
        dummy = mylist

        while list1 and list2:
            if list1[0] > list2[0]:
                mylist.next = list1[0]
                list1 = list1[1:]
            else:
                mylist.next = list2[0]
                list2 = list2[1:]
            mylist.next
        
        for value in list1:
            mylist.next = value
            mylist.next

        for value in list2:
            mylist.next = value
            mylist.next

        return dummy


        
sol = Solution()
print(sol.mergeTwoLists(list1 = [1,2,4], list2 = [1,3,4]))



#With some help
"""
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        mylist = ListNode()
        dummy = mylist

        while list1 and list2:
            if list1.val < list2.val:
                mylist.next = list1
                list1 = list1.next
            else:
                mylist.next = list2
                list2 = list2.next
            mylist = mylist.next
        
        
        while list1:
            mylist.next = list1
            list1 = list1.next
            mylist = mylist.next

        while list2:
            mylist.next = list2
            list2 = list2.next
            mylist = mylist.next
        
        return dummy.next
"""