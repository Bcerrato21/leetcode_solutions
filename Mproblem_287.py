# problem 287 Find the Duplicate Number 
'''
Given an array of integers 'nums' containing n+1 integers where each integer is in the 
range [1,n] inclusive.

There is only one repeated number in nums, return this repeated number

Must solve the problem without modifying the array & using constant extra space.

https://leetcode.com/problems/find-the-duplicate-number/description/
'''

from typing import List


class solution:
    def findDuplicate2(self, nums: List[int]) -> int:
        #how I would do this efficently with no space constraints
        seen = set()
        for num in nums:
            if num in seen:
                return num
            else:
                seen.add(num)
    
    def findDuplicate(self, nums: List[int]) -> int:

        fast = slow = nums[0]

        #find the intersection point in the cycle

        while True:
            fast = nums[fast]
            fast = nums[fast]
            slow = nums[slow]
            if fast == slow:
                return fast
            
        # then start at both the intersection point and the beginning of the list and iterate slow
        # once the two new pointers have intersected they will be at the duplicate

        

test = [1,2,3,4,5,6,6]
test2 = [3,5,4,4,1,2]

sol = solution()


print(sol.findDuplicate(test),
sol.findDuplicate(test2),
sol.findDuplicate2(test),
sol.findDuplicate2(test2))


'''
here is the real solution i created after watching a video on 
floyds cycle

basically the first set of fast and slow pointer when they meet is a confirmation that there is a cycle, 
and my floyds cycle the point that these pointer are at is the same amount away from the beginning of the 
cycle as starting from the beginning of the list would be with a new slow pointer.

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        fast = 0
        slow = 0
        slow_again = 0
        while True:
            fast = nums[fast]
            fast = nums[fast]
            slow = nums[slow]
            if fast == slow:
                while True:
                    slow = nums[slow]
                    slow_again = nums[slow_again]
                    if slow == slow_again:
                        return slow

'''