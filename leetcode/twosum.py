
# brute force solution
class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1 ,len(nums)):

                if(target - nums[i] == nums[j]):
                    return([i,j])

nums = [1,2,3,4,5]
target = 7
sol = Solution()
answer = sol.twoSum(nums, target)
print(answer) # time complexity is O(n^2) and space complexity is O(1)

# optimized solution 2 pass hashmap
from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap and hashmap[complement] != i:
                return [i, hashmap[complement]]
        # If no valid pair is found, return an empty list
        return []
nums = [1,2,3,4,5]
target = 7
sol = Solution()
answer = sol.twoSum(nums, target)
print(answer) # time complexity is O(n) and space complexity is O(n)

# optimized solution 1 pass hashmap
from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap:
                return [i, hashmap[complement]]
            hashmap[nums[i]] = i
        # Return an empty list if no solution is found
        return []
nums = [1,2,3,4,5]
target = 7
sol = Solution()
answer = sol.twoSum(nums, target)
print(answer) # time complexity is O(n) and space complexity is O(n)