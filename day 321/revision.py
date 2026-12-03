class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:

        output = []
        j = 0

        for i in range(1, n + 1):

            output.append("Push")

            if i == target[j]:
                j += 1
            else:
                output.append("Pop")

            if j == len(target):
                break

        return output
Solution = Solution()
print(Solution.buildArray([1,3],3))