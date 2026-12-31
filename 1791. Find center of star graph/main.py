# Not the most efficient way, but the fastest to me, built it in less than 5 minutes
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        lookup = {}
        
        for [u,v] in edges:
            # print(u,v)
            
            if u not in lookup:
                lookup[u] = 1
            else:
                lookup[u] = lookup[u]+1
                
            if v not in lookup:
                lookup[v] = 1
            else:
                lookup[v] = lookup[v]+1
    
        # Then select the one that appears n-1 times
        
        for item,value in lookup.items():            
            if value == len(edges):
                return item       
        
        return 0
    
l = [[1,2],[2,3],[4,2]]
sol = Solution()
print(sol.findCenter(l))