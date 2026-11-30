class Solution:
    def threeSumClosest(self, nums, target):
        nums.sort()
        closest=nums[0]+nums[1]+nums[2]
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                for k in range(j+1, len(nums)):
                    s=nums[i]+nums[j]+nums[k]
                    if abs(s-target)<abs(closest-target):
                        closest=s
        return closest
    #here we used brute force technique time complexity is O(n^3).
  #my logic is:
nums = [-1, 2, 1, -4]
target = 2
nums.sort() 

if nums[0]+nums[1]+nums[2] == target:
    print(nums[0]+nums[1]+nums[2])
elif nums[1]+nums[2]+nums[3] == target:
    print(nums[1]+nums[2]+nums[3])
else:
    print("not")
 
