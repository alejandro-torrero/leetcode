class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        # Cashier properties
        self.n = n
        self.discount = discount        
        self.products = {}
        
        # Process variables
        self.dispatched_customers=0
        
        for i in range(len(products)):
            self.products[products[i]] = prices[i]

        # print(self.products) # Print products dict
        
    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        self.dispatched_customers += 1
        
        for i in range(len(product)):            
            p_price = self.products[product[i]]
            
            if p_price:
                bill += p_price*amount[i]
                
        # print(f"Computed bill: {bill}")
                
        if self.dispatched_customers % self.n == 0:
            # print(f"Applying discount to {self.n} customer")
            
            bill = bill * ((100 - self.discount) / 100)
            
            # Restart counter
            self.dispatched_customers = 0        
            
        return bill    



n = 3
discount = 50
products=[1,2,3,4,5,6,7]
prices=[100,200,300,400,300,200,100]

obj = Cashier(n, discount, products, prices) # null
print(obj.getBill([1,2],[1,2])) # 500.0
print(obj.getBill([3,7],[10,10])) # 4000.0
print(obj.getBill([1,2,3,4,5,6,7],[1,1,1,1,1,1,1])) # 800.0
print(obj.getBill([4],[10])) # 4000.0
print(obj.getBill([7,3],[10,10])) # 4000.0
print(obj.getBill([7,5,3,1,6,4,2],[10,10,10,9,9,9,7])) # 7350.0
print(obj.getBill([2,3,5],[5,3,2])) # 2500.0

