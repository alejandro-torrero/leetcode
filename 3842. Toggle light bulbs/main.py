class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs_state = [0 for _ in range(100)]
        
        for i in bulbs:
            bulbs_state[i-1] = 1 if bulbs_state[i-1] == 0 else 0
            
        return [i+1 for i, v in enumerate(bulbs_state) if v == 1]
    
l =[10,30,20,10]
sol = Solution()
print(sol.toggleLightBulbs(l))