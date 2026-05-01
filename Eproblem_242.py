#Problem 242 
from collections import Counter

#This was my first guess and it was correct in the worst runtime.
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(t) == sorted(s)
    

# Upgraded this: from 19ms to 18, but obvious that sorted is a O(N) algorithm

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        return sorted(t) == sorted(s)
    
# need knowlege of sets to complete this problem

