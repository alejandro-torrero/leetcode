class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:        
        n = len(nums)
        ans = [None for _ in range(n)]
        
        for i in range(n):
            ans[i] = nums[nums[i]]             
        
        return ans
    
sol = Solution()
print(sol.buildArray([0,2,1,5,3,4]))