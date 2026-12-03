class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        nums.extend(nums)
        return nums
    
sol = Solution()
print(sol.getConcatenation([1,2,1]))