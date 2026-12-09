class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        res = 0
        prefix_sum = 0
        sufix_sum = sum(nums)
        
        # print(f'Sufic sum {sufix_sum}')
        
        for i in range(len(nums)-1):
            n = nums[i]
            
            # print(f'Processing for {n}')
            
            prefix_sum += n
            sufix_sum -= n
            
            # print(f'Computed values pre:{prefix_sum} suf:{sufix_sum}')
            
            if prefix_sum >= sufix_sum:
                res+=1
        
        return res
    
    
sol = Solution()
print(sol.waysToSplitArray([10,4,-8,7]))
print('---')
print(sol.waysToSplitArray([2,3,1,0]))