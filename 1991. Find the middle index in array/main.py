class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:                
        sufix_sum = sum(nums)
        prefix_sum = 0
        
        for i in range(len(nums)):
            n = nums[i]
            
            print(f'processing for i: {i} and n: {n}')        
                            
            sufix_sum -=n
                
            print(f'Current sums pre:{prefix_sum} suf: {sufix_sum}\n')        
            
            # Evaluate condition
            if sufix_sum == prefix_sum:
                return i
            
            # The current number is added after the evaluation is completed            
            prefix_sum += n
                                
        return -1
    
    
ls = [1,-1,4]
sol = Solution()
print(sol.findMiddleIndex(ls))