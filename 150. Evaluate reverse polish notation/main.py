import math
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        
        for token in tokens:
            if token in ['+','-','*','/']:
                  # Handle operation
                    # print(f'Handling operation {token}')
                    
                    b = stack.pop()
                    a = stack.pop()
                    
                    if token == '*':
                        stack.append(a*b)
                    elif token == '/':
                        stack.append(math.trunc(a/b))
                    elif token == '+':
                        stack.append(a+b)
                    elif token == '-':
                        stack.append(a-b)
            else:
                # processing number
                # print(f'Pushing number, {token}')
                stack.append(int(token))
              
                    
            # print(stack)
        
        return stack.pop()
    
    
l = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
sol = Solution()
print(sol.evalRPN(l))