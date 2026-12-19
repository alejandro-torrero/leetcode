class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        nums.sort()
        res = []
        i = 1
        j = 0
                
        # print(nums)
        
        while i <= len(nums):
            # print(f'Processing for {i} idx:{j}')
            
            if j >= len(nums):
                res.append(i)
                i+=1
                continue
            
            if nums[j] != i:
                # print('Searching for:',i)                                
                
                if nums[j] > i or j == len(nums)-1:
                     # print('Adding',i)
                    res.append(i)
                    i+=1                    
                else:
                    j+=1
            else:
                # print('Found',i)
                j+=1
                i+=1
                
        return res
        
sol = Solution()
print(sol.findDisappearedNumbers([4,3,2,7,8,2,3,1])) # [5, 6]
print(sol.findDisappearedNumbers([1,1])) # [2]
print(sol.findDisappearedNumbers([1,1,2,2])) # [3,4]