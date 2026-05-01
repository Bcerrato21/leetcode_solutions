#Problem 191 Number of 1 Bits 


class Solution:
    def hammingWeight(self, n: int) -> int:
        import math

class Solution:
    def hammingWeight(self, n: int) -> int:
        answer = 0
        digit = 1
        while n!=0:
            while digit*2 <= n:
                digit = digit*2
            n = n - digit
            answer = answer + 1
            digit = 1
            
            

        return answer


class Solution:
    def hammingWeight(self, n: int) -> int:
        ans = 0
        while n:
            if n & 1:
                ans = ans + 1
            n = (n >> 1)

        return ans
