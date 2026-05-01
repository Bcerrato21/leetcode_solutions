#problem 136 single number 

from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        seen = set() # create a new set
        for num in nums:
            if num in seen:
                seen.remove(num)
            else:
                seen.add(num)
        
        for num in seen:
            return num

    def singleNumba(self, nums: List[int]) -> int:
        final = 0
        for num in nums:
            final ^= num
        return 0
    #this is a better way using better space and time complexity, is xor...

    '''
    xor properties:
    doesnt matter the order
    doesnt matter the grouping
    if two numbers are the same, result of 1 ^ 1 is 0
    the result of zero and any number is that number ex. 9 ^ 0 = 0
    '''
    
    
    

        

sol = Solution()


lst = [1,1,2,2,3,3,44,5,5,6,6]
lst2 = [1,1,2,2,3,3,4,4,5,5,66]

print(sol.singleNumba(lst))
print(sol.singleNumba(lst2))


print("xor properties:")
print("doesnt matter the order")
print("doesnt matter the grouping")
print("if two numbers are the same, result of 1 ^ 1 is 0")
print(1^1)
print("the result of zero and any number is that number ex. 9 ^ 0 = 0")
print(9^0)
