class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        res = [v for v in prices]
        
        for i in range(len(prices)):            
            for j in range(i+1,len(prices)):
                if prices[j] <= prices[i]:
                    res[i] = res[i]-prices[j]
                    break
            
        return res    
    
prices = [8,4,6,2,3]
sol = Solution()
print(sol.finalPrices(prices))