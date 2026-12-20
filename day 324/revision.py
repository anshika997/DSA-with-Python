class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
      
        ans = []
        for i in nums1:
            found = False 
            for j in range(len(nums2)):
                if nums2[j] == i:
                    for k in range(j+1,len(nums2)):
                        if nums2[k] > i:
                            ans.append(nums2[k])
                            found = True
                            break
                    if not found :
                        ans.append(-1)
                    break
        return ans
Solution = Solution()
print(Solution.nextGreaterElement([2,4],[1,2,3,4]))