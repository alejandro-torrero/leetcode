# Not as efficient as i would like
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        current_num = None
        current_num_count = 0
        # Index to control where to add the values
        last_idx = 0
        i = 0
        
        while i < len(nums):
            print(f'Processing for i:{i} with value: {nums[i]}')            
            
            if current_num == None:
                current_num = nums[i]
                current_num_count = 1
                nums[last_idx] = current_num
                last_idx +=1
                i+=1
                print(f'Defining current_num: {current_num}')
                continue
            
            if current_num == nums[i]:
                print(f'Found repeated number at i: {i} val: {nums[i]}')
                j = i
                
                while j < len(nums):
                    if current_num == nums[j]:                            
                        if current_num_count <2:
                            print(f'Adding val:{current_num} at {last_idx}')
                            nums[last_idx] = nums[j]
                            current_num_count +=1
                            last_idx +=1
                            
                        # else Skip repeated numbers
                    else:
                        # Found a different number
                        print(f'Breaking find cycle at j: {j}')
                        current_num = None
                        i = j
                        break
                                        
                    j+=1
                                
                if j > len(nums)-1:
                    # We got to the end
                    print('Got to the end')
                    i = len(nums)
                                    
            else:                
                current_num = None
            
        return last_idx
        
    
arr = [0,0,1,1,1,1,2,3,3]
sol = Solution()
print(f'k: {sol.removeDuplicates(arr)}')
print(arr)