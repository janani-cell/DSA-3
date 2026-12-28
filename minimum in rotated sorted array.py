class Solution:
    def findMin(self, nums):
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
               
                left = mid + 1
            else:
               
                right = mid

        return nums[left]

Time Complexity: O(log n) - Binary Search
my logic:
def findMin(nums):
    return min(nums)

print(findMin([4, 5, 6, 7, 0, 1, 2])) 
