class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        res = [0 for _ in range(n)]
        stack = []
        prev = 0
        for log in logs:
            idx,op,tx = log.split(':')
            # print(idx,op,tx) 
            
            if op == 'start':
                # Check last function
                if len(stack) > 0:                                        
                    # print('Handling interruption')
                    # We are starting a new execution, compute units
                    res[int(stack[-1])] += int(tx) - prev
                
                stack.append(idx)
                prev = int(tx)
            elif op == 'end':
                # Compute units
                res[int(idx)] += int(tx) - prev + 1
                
                stack.pop()

                prev = int(tx) +1
            # print(res)
        
        return res

n = 2
logs = ["0:start:0","1:start:2","1:end:5","0:end:6"]
sol = Solution()
print(sol.exclusiveTime(n,logs))