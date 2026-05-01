# problem 3 longest substring 
from collections import defaultdict


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        varify_dict = defaultdict(list) # Create Dictionary
        looping = len(s)
        counter = 0
        result = 0

        for i in range(looping):
            for char in s:
            
                if char not in varify_dict[i]:
                    varify_dict[i].append(char)
                    counter+=1
                
                else:
                    break
            
            if counter >= result:
                    result = counter
            counter = 0
            s = s[1:]

        return result
        
