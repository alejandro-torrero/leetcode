# I couldnt completly undrstand this problem so I had to study the leetcode editorial explanation, therefore the way this approach is amde is 100% based on the explanation

class Solution:
    def nthUglyNumber(self, n: int) -> int:        
        ugly_numbers_set = set()
        ugly_numbers_set.add(1)
        
        # Start by having the first ugly number
        ugly_number = 1
        
        # Compute n ugy numbers by mulitplying each one by one of the 3 factors
        
        for i in range(n):
            ugly_number = min(ugly_numbers_set)
            ugly_numbers_set.remove(ugly_number)

            # Insert the next potential ugly numbers
            ugly_numbers_set.add(ugly_number * 2)
            ugly_numbers_set.add(ugly_number * 3)
            ugly_numbers_set.add(ugly_number * 5)
        
        return ugly_number
    
    
sol = Solution()
print(sol.nthUglyNumber(1))