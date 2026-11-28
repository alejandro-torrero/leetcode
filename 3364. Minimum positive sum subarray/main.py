class Solution:
    def minimumSumSubarray(self, nums: list[int], l: int, r: int) -> int:
        res = float('inf')
        
        lengths = range(l,r+1)
        
        for w in lengths:
            # print(f'Evaluate subarray of length {w}')
            if res == 1:
                return 1
            
            for i in range(len(nums)):
                if i + w>len(nums):
                    break
                
                windowSum = sum(nums[i:i+w])
                # print(nums[i:i+w], windowSum,res)
                if windowSum > 0:
                    res = min(res,windowSum)
                    if res == 1:
                        break
                    
        return res if res != float('inf') else -1
    
sol = Solution()
print(sol.minimumSumSubarray([3, -2, 1, 4],2,3))