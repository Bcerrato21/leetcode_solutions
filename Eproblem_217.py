# Problem 217 
from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        content_nums = {}  # create generic hashmap
        for n in nums: # iterate through each number in nums
            if n in content_nums: # check if number in nums has been seen before
                return True
            content_nums[n] = "" # track "seen" numbers in the hashmap values
        return False