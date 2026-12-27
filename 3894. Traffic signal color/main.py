class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return 'Green'
        
        if timer == 30:
            return 'Orange'
        
        if 30 < timer and timer <= 90:
            return 'Red'
        
        return 'Invalid'
    
    
sol = Solution()
print(sol.trafficSignal(60))