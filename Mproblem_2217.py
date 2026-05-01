# problem 2217 1/16/2026
# probably took too long and needs to be simplified but my 5th day doing leetcode
from typing import List

class Solution:
    def kthPalindrome(self, queries: List[int], intLength: int) -> List[int]:
        print(max(queries))
        returnList = []
        maxPossible = int(10**(intLength//2 + intLength%2) - 10**((intLength//2 + intLength%2)-1))
        sideLength = int(10 ** ((intLength//2)-1)) #controls length of half of each palindrome
        sideVal = 0
        middle = 0


        if intLength == 1:
            #intLen == 1 case
            for query in queries:
                if query > maxPossible:
                    returnList.append(-1)
                else:
                    returnList.append(query)   
        elif intLength % 2 == 1:
            # ODD CASE
            for query in queries:
                if query > maxPossible:
                    returnList.append(-1)
                else:
                    sideVal = sideLength + ((query-1)//10)
                    middle = ((query-1) % 10)
                    stringOfVal = str(sideVal)
                    stringOfMiddle = str(middle)
                    reverseStringOfVal = stringOfVal[::-1]
                    returnList.append(int(stringOfVal+stringOfMiddle+reverseStringOfVal))
        else:
            #EVEN CASE
            for query in queries:
                if query > maxPossible:
                    returnList.append(-1)
                else:
                    sideVal = sideLength + query-1
                    stringOfVal = str(sideVal)
                    reverseStringOfVal = stringOfVal[::-1]
                    returnList.append(int(stringOfVal+reverseStringOfVal))

        return(returnList)


sol = Solution()
print(sol.kthPalindrome([1,2,3,4,5,90], 3))


''' Simplified answer found online CRAZY
def kthPalindrome(self, queries, l):
        base = 10 ** ((l - 1) / 2)
        res = [q - 1 + base for q in queries]
        for i,a in enumerate(res):
            a = str(a) + str(a)[-1 - l % 2::-1]
            res[i] = int(a) if len(a) == l else -1
        return res
        
'''