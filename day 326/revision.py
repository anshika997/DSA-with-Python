class Solution:
    def makeGood(self, s: str) -> str:
        stack = []
        while len(s)>0: 
            for i in range(len(s)):
                if stack and abs(ord(stack[-1])-ord(s[i]))==32:
                    stack.pop()
                else:
                    stack.append(s[i])
            return "".join(stack) 
Solution=Solution()
print(Solution.makeGood("leEeetcode"))