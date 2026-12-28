class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        stack = []
        i = 0
        j = 0
        n_list = range(1,n+1)
        
        while i < len(target) and j < len(n_list):
            
            if target[i] == n_list[j]:
                stack.append('Push')
                i+=1
                j+=1
            elif target[i] != n_list:
                stack.append('Push')
                stack.append('Pop')
                j+=1        
        
        return stack
    
    
sol = Solution()
print(sol.buildArray([1,2,3],3))