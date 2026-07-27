class Solution(object):
    def isSameAfterReversals(self, num):
        return num == 0 or num%10 != 0
nums = int(input("Enter the value of num: "))
sol = Solution()
print(sol.isSameAfterReversals(nums))