class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        stack = prices.copy()
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                if prices[j] <= prices[i]:
                    stack[i]=prices[i]-prices[j]
                    break

        return stack
Solution = Solution()
print(Solution.finalPrices([8,4,6,2,3]))