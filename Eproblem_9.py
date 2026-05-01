#problem 9 
class Solution:
    def isPalindrome(self, x: int) -> bool:
        string_x = str(x)
        reversed_x = ""
        for i in range(len(string_x),0, -1):
            reversed_x += string_x[i-1:]
            string_x = string_x[:i-1]
        print (reversed_x == str(x))
        print (reversed_x,str(x))
        print (str(x)[::-1] + " HERE IS THE CXORRECT WAY TO REVERSE A STRING")
        return (reversed_x == str(x))

sol = Solution()
sol.isPalindrome(x = 12133311)