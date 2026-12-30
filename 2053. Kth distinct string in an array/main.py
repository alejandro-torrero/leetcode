class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        lookup = {}
        
        for i in range(len(arr)):
            if arr[i] in lookup:
                lookup[arr[i]] = lookup[arr[i]]+1
            else:
                lookup[arr[i]] =1                
        
        positions = []
        
        for item,val in lookup.items():
            if val == 1:
                positions.append(item)
                
        return positions[k-1] if k <= len(positions) else ""
    
    
l = ["d","b","c","b","c","a"]
k = 2
sol = Solution()
print(sol.kthDistinct(l,k))