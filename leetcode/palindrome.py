# brute force approach

class Solution(object):
    def isPalindrome(self, x):
        reverse = 0
        y = x
        while(x>0):
            x1 = x%10
            reverse = reverse *10 + x1
            x = x//10
        if(reverse == y):
            return True
        else:
            return False
x = 121
sol = Solution()
print(sol.isPalindrome(x)) # time compplexity is o(log n) and space complexity is o(1)

