class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        lookup = {}        
        
        for c in s:
            if c in lookup:
                lookup[c] += 1                                
            else:
                lookup[c] = 1 
                
        counts = []
        
        for item in lookup:            
            counts.append(lookup[item])
            
        counts.sort()
        
        if len(counts) - k <=0:
            return 0
        
        return sum(counts[:len(counts)-k])
        
    
    
    
txt = 'abc'
sol = Solution()
print(sol.minDeletion(txt,2))