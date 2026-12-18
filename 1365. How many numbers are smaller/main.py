class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        res = []
        
        sorted_array = nums.copy()
        
        sorted_array.sort()        
        
        for i in range(len(nums)):
            res.append(len(sorted_array[0:sorted_array.index(nums[i])]))
                
        return res
    
    
sol = Solution()
print(sol.smallerNumbersThanCurrent([8,1,2,2,3]))