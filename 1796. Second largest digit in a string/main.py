class Solution:
    def secondHighest(self, s: str) -> int:
        ls = [int(c) for c in s if c.isnumeric()]
        
        st = set(ls)
        ls =list(st)
        ls.sort()
        
        
        print(ls)
        
        return ls[-2] if len(ls) >=2 else -1
        
    
s = 'dfa12321afd'
sol = Solution()
print(sol.secondHighest(s))