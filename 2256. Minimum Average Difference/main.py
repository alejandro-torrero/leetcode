class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        
        if len(nums) == 0 or len(nums) == 1:
            return 0
        
        sufix_sum = sum(nums)
        prefix_sum = 0
        idx = -1 # Represents the index of the minimum avg diff
        min_avg = float('inf')
        
        # print(f'Prefix sum {sufix_sum}')
        
        for i in range(len(nums)):            
            n = nums[i]
            
            # Compute prefix and sufix sums
            sufix_sum -= n
            prefix_sum += n
            
            # print(f'Processing for n: {n} pre: {prefix_sum} suf:{sufix_sum}')

            # Handle avg
            sufix_avg = 0
            
            if i != len(nums)-1:                
                sufix_avg = sufix_sum // (len(nums)-i-1)
                
            prefix_avg = prefix_sum // (i+1)
            avg_diff = abs(prefix_avg-sufix_avg)
            
            # print(f'Avergaes pre: {prefix_avg} suf:{sufix_avg} diff: {avg_diff}\n\n')
            
            if avg_diff < min_avg:
                idx = i
                min_avg = avg_diff
        
        return idx
            
            
    
    
arr =[2,5,3,9,5,3]
sol = Solution()
print(sol.minimumAverageDifference(arr))