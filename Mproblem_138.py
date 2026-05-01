#problem 138 Copy List with Random Pointer 

# Definition for a Node.
from typing import Optional


class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        dictionary = dict()
        counter = 1

        while head:
            head = head.next

        return 1
    
sol = Solution()
sol.copyRandomList()

'''

"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':


        headsave = head
        newlist = Node(1)
        dummy = newlist
        dummy2 = newlist
        dictionary = dict()
        counter = 1

        while head:
            ran = head.random
            ran = ran.val if ran else None
            nxt = head.next
            nxt = nxt.val if nxt else None
            dictionary[head.val] = [ran,nxt]
            #print(dictionary[head.val])
            head = head.next
            
        for key in dictionary:
            newlist.next = Node(key)
            dictionary[key].append(newlist.next)
            newlist = newlist.next
            #print(dictionary[key])

        while dummy:
            if dummy.val in dictionary:
                random_node = dictionary[dummy.val][1]
                random_pointer = dictionary[random_node][2] if dummy.val else None

            dummy = dummy.next


        #print(dictionary.values())
        return dummy2.next What I tried to make for 1 hour, and thought about for like 2 days... 
        had the right idea but was easier than i thought...

'''

#lovely solution that I love very much and probably took way too long to reach but its okay I still love it :)
"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        newlist = Node(1)
        all_nodes = dict()

        curr = head
        dummy = newlist


        while curr:
            newhead = Node(curr.val)
            all_nodes[curr] = newhead #dict + node with Val,NONE,NONE
            dummy.next = newhead #answer ll + node with Val,NONE,NONE
            dummy = dummy.next
            curr = curr.next #iterate through ll
        

        curr = head
        dummy = newlist.next
        while curr:
            dummy.random = all_nodes[curr.random] if curr.random else None
            dummy = dummy.next
            curr = curr.next
            

        return newlist.next
        