class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        for i in operations:
            # if i not in ['C','D','+']:
            #     stack.append(i)
            if  i == 'C':
                stack.pop()
            elif i == 'D':
                stack.append(stack[-1]*2)
            elif i == '+':
                stack.append(stack[-1]+stack[-2])
            else:
                # return sum(int(stack))
                stack.append(int(i))
        return sum(stack)
            
Solution=Solution()
print(Solution.calPoints(["5","2","C","D","+"]))