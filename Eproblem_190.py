#easy problem 190: Reverse Bits
class Solution:
    def reverseBits(self, n: int) -> int:
        ans = ""
        while(len(ans)<= 31):
            ans = ans + str(n & 1)
            n = n>>1

        return int(ans,2) # when i do int(ans,2) this turns a base 2 binary number into an integer


"""
cool solution one line

Time complexity: O(1). Space complexity: O(1).

class Solution:
    def reverseBits(self, n: int) -> int:
        return int(f'{n:032b}'[::-1],2)


"""
        

sol = Solution()
print(sol.reverseBits(4))
