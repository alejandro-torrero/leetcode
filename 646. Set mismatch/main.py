class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        nums.sort()
        n = len(nums)

        duplicate = -1
        missing = -1

        i = 1
        j = 0

        while i <= n:
            if j < n and nums[j] == i:
                if j + 1 < n and nums[j] == nums[j + 1]:
                    duplicate = nums[j]
                    j += 1
                j += 1

            else:
                missing = i

            i += 1

        return [duplicate, missing]
    
sol = Solution()
print(sol.findErrorNums([1,2,2,4])) # [2,3]
print(sol.findErrorNums([1,1]))     # [1,2]
print(sol.findErrorNums([2,2]))     # [2,1]
print(sol.findErrorNums([2,3,2]))   # [2,1]
print(sol.findErrorNums([3,3,1]))   # [3,2]
print(sol.findErrorNums([1,5,3,2,2,7,6,4,8,9]))   # [2,10]
print(sol.findErrorNums([3,2,3,4,6,5]))   # [3,1]