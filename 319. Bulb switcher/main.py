import math
# I didnt get to this solution myself, I tried a brute force aproximation which (easily) proved wrong as the range of values that n can have is gigant
# I had to see the Editorial approach to understand how this could be solved with math
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(math.sqrt(n))
    
    
sol = Solution()
print(sol.bulbSwitch(3))