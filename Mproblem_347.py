# problem 347 

# There are way faster ways to do this using sets, learn sets also this works: AND LEARN HEAPS
'''
c = Counter(nums)
return [x[0] for x in c.most_common(k)]
'''
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #print("Hi")
        f = {} # f is used to track the frequencies of ints in nums
        r = [[] for _ in range (len(nums))] # r is the return list which contains all number frequencies sorted
        a = [] # will contain the k highest occuring ints

        for i in nums:
            f[i] = f.get(i,0) + 1 #F.get will take either the value of f[i]  or set the value of F[i] to zero then add one to this value
        
        for g,n in (f.items()): # add all of the numbers to their corresponding frequency index in the nested list, 'r'
            r[n].append(g)

        for i in range(len(r)-1, 0, -1): # return only the k most frequently appearing elements
            for element in (r[i]):
                a.append(element)
                if len(a) == k:
                    return(a)




        print (max(f.keys()))
        print (f.values())
        print (f.keys())
        print (sorted(f.items()))

sol = Solution()
print(sol.topKFrequent(nums = [1,2,1,2,1,2,3,1,3,2], k = 2))