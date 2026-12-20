class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res = 0
        
        for i in range(len(nums)):
            # print(f'Processing for i: {i} val: {nums[i]}')
            min_val = float('inf')
            max_val = float('-inf')
            
            for j in range(i,len(nums)):
                max_val = max(max_val,nums[j])
                min_val = min(min_val,nums[j])
            
                res += max_val-min_val            
            
        return res
                


arr = [1,2,3]
sol = Solution()
print(sol.subArrayRanges(arr))