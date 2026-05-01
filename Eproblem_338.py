#problem 338 counting bits 
from typing import List


class Solution:


    def cheating(self, n:int) -> List[int]:
        return[i.bit_count() for i in range(n+1)]
    
    #fastest and best w/o cheating and using c++ code^
    def countBits(self, n: int) -> List[int]:
        ans = [0]
        for i in range(1,n+1,1):
            ans.append((i & 1) + ans[(i)>1])
            print (i)
        return ans

    def countBits1(self, n: int) -> List[int]:
        ans = [0 for _ in range (n+1)]
        i = 0
        while i <= n:
            bitchar = str(bin(i))
            for char in bitchar:
                print (char)
                if char == '1':
                    ans[i] += 1
            i += 1
        return ans
            
#does someting cool but not what i asked haha
    def countBits2(self, n: int) -> List[int]:
        ans = [0 for _ in range (n+1)]
        for i in range (n+1):
            print("newloop " + str(i))
            bitnum = i
            var = len(bin(bitnum))
            for x in range (var):
                print(bin(bitnum), x, ans)
                if bitnum & 1:
                    ans[x] += 1
                bitnum = (bitnum >> 1)
        
        return ans
        

n = 5

sol = Solution()
eleven = 11#erm
print(sol.countBits(n))
print(sol.cheating(n+eleven))

