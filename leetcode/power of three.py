class Solution(object):
    def isPowerOfThree(self, n):
        if n <= 0:
            return False

        while n % 3 == 0:
            n //= 3

        return n == 1
n = int(input("Enter a number: "))
sol = Solution()
print(sol.isPowerOfThree(n)) #time complexity is O(log3(n))