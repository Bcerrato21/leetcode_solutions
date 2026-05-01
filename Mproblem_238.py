"Problem 238" 
import math
from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        RtL = [1]
        prevNum = 1

        for num in nums[::-1]:
            prevNum = num*prevNum
            RtL.append(prevNum)

        RtL = RtL[::-1][1:]
        prevNum = 1

        for i,num in enumerate(nums):
            RtL[i] = RtL[i] * prevNum
            prevNum = num*prevNum
            

        '''
        LtR = LtR[:-1]
        RtL = RtL[::-1][1:]
        
        for i,num in enumerate(RtL):
            LtR[i] = LtR[i] * num
        '''
        return RtL
        


nums = [1,2,3,4]
sol = Solution()
print(sol.productExceptSelf(nums))

# this works in O(n^2) time