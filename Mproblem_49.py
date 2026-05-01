from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        wordmap = defaultdict(list)

        for index,word in enumerate(strs):
            joined_sorted = "".join(sorted(word)) #turns word into a sorted list of chars
            #joined_sorted = "".join(sorted_chars) #join the characters of the sorted list
            wordmap[joined_sorted].append(word) #append the word from the original string with excisting letter combination
        
        return list(wordmap.values()) # have to use append instead of += because for some reason += will make it so adds chars instead of entire string
    
        #return wordmap.items()
        #return wordmap.keys()
    
sol = Solution()
print(sol.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))