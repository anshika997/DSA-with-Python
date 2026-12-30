class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ans=[]
        for i in range (len(nums)):
            for j in range (i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    ans.append(i)
                    ans.append(j)
                    return ans
             
        return ans
Solution = Solution()
print(Solution.twoSum([3,2,4],6))