class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
       solve=[]
       for i in range (len(nums)-2):
            for j in range(i+1,len(nums)-1):
                for k in range(j+1,len(nums)):
                    if (nums[i]+nums[j]+nums[k])==0:
                        triplet=sorted([nums[i],nums[j],nums[k]])
                        if triplet not in solve:
                            solve.append(triplet)
                    
       return solve

sln=Solution()
print(sln.threeSum([-100,-70,-60,110,120,130,160]))