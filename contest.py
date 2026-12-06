MY LOGIC:
class Solution:
    def simulateArray(self, nums):
        left = 0
        right = len(nums) - 1
        while left < right:
            if nums[i] > nums[i-1] and nums[i] <= nums[i+1]:
                return (+1) + (-1) == 0
            elif nums[i] > nums[i - 1] == False and nums[i] <= nums[i + 1] == True:
                return -1
            elif nums[i] > nums[i - 1] == True and nums[i] <= nums[i + 1] == False:
                return +1
            else:
                return 0

        left += 1
        right -= 1
        return nums
      #these is my logic
      #now code is:
      class Solution:
    def simulateArray(self, nums, k):
        n = len(nums)

        for _ in range(k):
            updated = nums[:]

            for i in range(n):

                if i > 0 and nums[i] > nums[i-1]:
                    updated[i] += 1

                if i < n-1 and nums[i] <= nums[i+1]:
                    updated[i] -= 1

            nums = updated  

        return nums
